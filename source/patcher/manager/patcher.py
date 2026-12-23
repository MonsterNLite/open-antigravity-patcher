import os
import re
import sys
import errno
import mmap
import shutil
import contextlib
import filecmp
from packaging.version import Version
from enum import Enum

from patcher.i18n import tr
from patcher.constants import COLOR_CYAN, MIN_ANTIGRAVITY_VERSION
from patcher.manager.discovery import find_asar_relative_to_manager, read_package_json_from_asar
from patcher.utils.console import (
    color,
    info,
    hint,
    ok,
    warn,
    err,
    step,
    print_panel,
)
from patcher.utils.file import (
    file_hash,
    file_size,
    format_bytes,
    fix_posix_permissions,
    resign_macos_bundle,
    resign_macos_binary,
    ensure_macos_writable,
)
from patcher.utils.update import handle_patch_failure
from patcher.utils.admin import terminate_processes
from patcher.utils.atomic import atomic_replace_posix, apply_patches_to_data

BAK_EXT = ".agybak"


class VersionStatus(Enum):
    OK = "ok"
    TOO_OLD = "too_old"
    NOT_FOUND = "not_found"
    PARSE_ERROR = "parse_error"


class Gate:
    def __init__(self, sig, patched, fix, offset=0, desc=""):
        self.sig = re.compile(sig, re.S)
        self.patched = re.compile(patched, re.S)
        self.fix = fix
        self.offset = offset
        self.desc = desc

    def find(self, data):
        m = self.patched.search(data)
        if m:
            return ("patched", m.start() + self.offset)
        m = self.sig.search(data)
        if not m:
            raise LookupError(tr("pattern.missing"))
        if self.sig.search(data, m.end()):
            raise LookupError(tr("pattern.ambiguous"))
        return ("unpatched", m.start() + self.offset)

    def resolve(self, data):
        """(kind, write-offset, concrete-gate). The concrete gate carries the fix bytes
        and label to apply — so a MultiGate can hand back the arch-matching sub-gate."""
        kind, off = self.find(data)
        return kind, off, self


class MultiGate:
    """One logical gate whose machine code differs per CPU arch (the Manager's auth check
    compiles to distinct amd64 vs arm64 instructions), so it declares one Gate signature
    per arch. A given binary matches exactly one — different archs share no byte pattern —
    so there's no ambiguity; the first that finds a match wins."""

    def __init__(self, *gates, desc=""):
        self.gates = gates
        self.desc = desc

    def resolve(self, data):
        err = None
        for g in self.gates:
            try:
                return g.resolve(data)
            except LookupError as e:
                err = e
        raise err or LookupError(tr("pattern.none"))


# language_server.exe / language_server (Go binary) auth validator gate:
# cmp byte[rax+8],0 ; je short  ->  mov byte[rax+8],1 ; nop*2 (x64)
# ldrb w3,[x0,#8] ; tbz w3,#0,skip  ->  mov w3,#1 ; strb w3,[x0,#8] (arm64)
# (hasValidAuth=true)
# (wildcarded/re.S displacements)
MANAGER_GATE_X64 = Gate(
    rb"\x80\x78\x08\x00\x74.\x48\x8b.\x24.\x48\x89.\x60",
    rb"\xc6\x40\x08\x01\x90\x90\x48\x8b.\x24.\x48\x89.\x60",
    b"\xc6\x40\x08\x01\x90\x90",
    offset=0,
    desc="hasValidAuth=true (x64)",
)

# 2.42+ x64: same check, but the auth-result spill after the branch now uses
# a disp32 frame slot (`mov rdx,[rsp+0x88] ; mov [rax+0x60],rdx`), so the old
# disp8 signature no longer matches. Located in
# authclient.(*PersonalAuthValidator).Validate.
MANAGER_GATE_X64_242 = Gate(
    rb"\x80\x78\x08\x00\x74.\x48\x8b.\x24....\x48\x89.\x60",
    rb"\xc6\x40\x08\x01\x90\x90\x48\x8b.\x24....\x48\x89.\x60",
    b"\xc6\x40\x08\x01\x90\x90",
    offset=0,
    desc="hasValidAuth=true (x64, 2.42+)",
)

# arm64: force hasValidAuth and remove the token-attachment branch.
#   ldrb w3,[x0,#8] ; tbz w3,#0,skip  ->  mov w3,#1 ; strb w3,[x0,#8]
# The branch displacement spans the low byte, so accept every encoding that keeps
# Rt=w3. Builds use either one or two setup instructions before the token stp.
_ARM64_TBZ_W3_BIT0 = rb"[\x03\x23\x43\x63\x83\xa3\xc3\xe3]..\x36"
_ARM64_TOKEN_SETUP = rb"(?:....){1,2}\x03\x10\x06\xa9"
MANAGER_GATE_ARM64 = Gate(
    rb"\x03\x20\x40\x39" + _ARM64_TBZ_W3_BIT0 + _ARM64_TOKEN_SETUP,
    rb"\x23\x00\x80\x52\x03\x20\x00\x39" + _ARM64_TOKEN_SETUP,
    b"\x23\x00\x80\x52\x03\x20\x00\x39",
    offset=0,
    desc="hasValidAuth=true (arm64)",
)

# 2.42+ arm64: same logical check moved to
# `ldrb w4,[x3,#8] ; tbz w4,#0,skip ; ldp x4,x5,[sp,#0xNN] ; stp x4,x5,[x3,#0x60]`.
# The stack slot (0x98 in 2.42, 0xa8 in 2.43) is wildcarded so minor frame
# changes keep matching; only bit0 of hasValidAuth is forced to 1.
MANAGER_GATE_ARM64_242 = Gate(
    rb"\x64\x20\x40\x39[\x04\x24\x44\x64\x84\xa4\xc4\xe4]..\x36"
    rb"\xe4\x97[\x40-\x7f]\xa9\x64\x14\x06\xa9",
    rb"\x84\x00\x80\x52[\x04\x24\x44\x64\x84\xa4\xc4\xe4]..\x36"
    rb"\xe4\x97[\x40-\x7f]\xa9\x64\x14\x06\xa9",
    b"\x84\x00\x80\x52",
    offset=0,
    desc="hasValidAuth=true (arm64, 2.42+)",
)

MANAGER_GATE = MultiGate(
    MANAGER_GATE_X64,
    MANAGER_GATE_X64_242,
    MANAGER_GATE_ARM64,
    MANAGER_GATE_ARM64_242,
    desc="hasValidAuth=true",
)


def check_antigravity_version(asar_path):
    ver_str = read_package_json_from_asar(asar_path)
    if ver_str is None:
        return VersionStatus.NOT_FOUND, None

    try:
        detected = Version(ver_str)
        minimum = Version(MIN_ANTIGRAVITY_VERSION)
        status = VersionStatus.OK if detected >= minimum else VersionStatus.TOO_OLD
        return status, ver_str
    except Exception:
        return VersionStatus.PARSE_ERROR, ver_str


@contextlib.contextmanager
def _scan_data(f):
    # Reading a modified signed Mach-O through mmap can cause an uncatchable
    # CODESIGNING SIGKILL on macOS, including during post-write verification.
    if sys.platform == "darwin":
        f.seek(0)
        yield f.read()
        return
    if os.fstat(f.fileno()).st_size == 0:
        yield b""
        return
    mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    try:
        yield mm
    finally:
        mm.close()


@contextlib.contextmanager
def _mapped(path):
    """用于扫描特征码的只读字节视图。

    在 macOS 上不对已签名文件做内存映射（有 SIGKILL 风险），
    而是通过 _scan_data 读取；其他系统使用零拷贝 mmap。"""
    with open(path, "rb") as f:
        with _scan_data(f) as data:
            yield data


def is_locked(path):
    """
    若文件被占用（应用正在运行）则返回 True。

    在 POSIX 上即使进程正在运行，也可以通过 os.replace 替换文件，
    因此只有 Windows 才视为会被锁定。

    注意：在 POSIX 上这并不能保证文件未被使用。
    如果确实需要判断占用情况，需要更复杂的逻辑
    （例如检查进程或文件锁）。
    """
    if os.name != "nt":
        return False

    try:
        with open(path, "r+b"):
            return False
    except OSError:
        return True


def get_status(path):
    if not path or not os.path.isfile(path):
        return ("unknown", None)
    try:
        with _mapped(path) as d:
            try:
                state, off, g = MANAGER_GATE.resolve(d)
                return (state, g)
            except LookupError:
                return ("unknown", None)
    except OSError:
        return ("unreadable", None)


def is_already_patched(path):
    return get_status(path)[0] == "patched"


def _make_backup(path):
    bak = path + BAK_EXT
    if os.path.exists(bak):
        if filecmp.cmp(path, bak, shallow=False):
            return
        info(tr("backup.refresh", os.path.basename(path), BAK_EXT))
    else:
        info(tr("backup.create", os.path.basename(path), BAK_EXT))
    if sys.platform == "darwin":
        # .app 包内的文件常带有 uchg 标志：若未先执行 chflags，
        # 即使是 root 在 copy2 时也会收到 Errno 1 Operation not permitted。
        ensure_macos_writable(path)
    try:
        shutil.copy2(path, bak)
    except (PermissionError, OSError) as e:
        # macOS 上的 EPERM（errno 1）几乎总是由 immutable 标志/属主导致。
        # 移除标志后重试一次，若仍失败则向外抛出，
        # 由 do_patch_manager 显示易懂的提示而不是 traceback。
        need_retry = (
            sys.platform == "darwin"
            and isinstance(e, OSError)
            and e.errno in (errno.EPERM, errno.EACCES)
        )
        if need_retry:
            warn(tr("backup.flags"))
            ensure_macos_writable(path)
            shutil.copy2(path, bak)
        else:
            raise
    fix_posix_permissions(bak)
    ok(tr("backup.info", os.path.basename(bak), format_bytes(file_size(bak))))


def do_patch_manager(path):
    from patcher.cli import confirmed

    if not path or not os.path.isfile(path):
        from patcher.cli import offer_download_and_block
        offer_download_and_block("Antigravity App", target_type="manager")
        return

    info(tr("file.target", color(path, COLOR_CYAN)))
    hint(tr("file.size", color(format_bytes(file_size(path)), COLOR_CYAN)))

    # 未识别的新版不能触发写锁测试、关闭应用或覆盖原有备份。
    status, _ = get_status(path)
    if status == "unreadable":
        err(tr("app.unreadable"))
        return
    if status == "patched":
        hint(tr("app.already"))
        return
    if status != "unpatched":
        err(tr("app.unsupported"))
        hint(tr("app.inspect"))
        return

    hash_before = file_hash(path)

    # 检查 Antigravity 版本（从 app.asar 中的 package.json 读取）
    asar_path = find_asar_relative_to_manager(path)
    if asar_path:
        ver_status, ver_str = check_antigravity_version(asar_path)
        if ver_status == VersionStatus.TOO_OLD:
            err(tr("version.unsupported", ver_str))
            err(tr("version.minimum", MIN_ANTIGRAVITY_VERSION))
            hint(tr("app.update"))
            if not confirmed(tr("confirm.continue")):
                return
        elif ver_status == VersionStatus.NOT_FOUND:
            warn(tr("app.no_version"))
            if not confirmed(tr("version.skip")):
                return
        elif ver_status == VersionStatus.PARSE_ERROR:
            warn(tr("version.invalid", ver_str))
            if not confirmed(tr("confirm.continue")):
                return
    print()

    write_success = False
    off = 0
    for attempt in range(2):
        if is_locked(path):
            if attempt == 0:
                warn(tr("app.locked"))
                if confirmed(tr("app.terminate")):
                    terminate_processes(["Antigravity", "Antigravity IDE", "antigravity", "antigravity-ide", "language_server"])
                    import time
                    time.sleep(1.5)
                    continue
            err(tr("app.close"))
            return

        matched_gate = None
        try:
            with _mapped(path) as d:
                try:
                    kind, off, matched_gate = MANAGER_GATE.resolve(d)
                except LookupError as e:
                    err(f"{e}")
                    handle_patch_failure()
                    return
                if kind == "patched":
                    warn(tr("app.changed"))
                    return
        except OSError as e:
            err(tr("read.error", e))
            return

        try:
            _make_backup(path)
        except (PermissionError, OSError) as e:
            err(tr("backup.error", e))
            if sys.platform == "darwin":
                hint(tr("app.denied"))
                hint(tr("mac.restart"))
                hint("  " + tr("mac.command"))
                hint(tr("mac.immutable"))
            else:
                hint(tr("permission.required"))
            handle_patch_failure()
            return

        try:
            if os.name == "nt":
                # Windows：直接写入，并检查锁定状态
                with open(path, "r+b") as f:
                    bdata = bytearray(f.read())

                    # 校验（偏移、边界、大小）并应用补丁
                    bdata = apply_patches_to_data(bdata, [(off, matched_gate)])

                    f.seek(0)
                    f.write(bdata)
                    f.flush()
                    os.fsync(f.fileno())
            else:
                # POSIX：通过临时文件进行原子替换
                with open(path, "rb") as f:
                    bdata = bytearray(f.read())

                # 校验（偏移、边界、大小）并应用补丁
                bdata = apply_patches_to_data(bdata, [(off, matched_gate)])

                # 使用安全的临时文件进行原子替换
                # （macOS 上 .app 目录可能带有 uchg —— 在 mkstemp 之前先移除）
                if sys.platform == "darwin":
                    ensure_macos_writable(path)
                atomic_replace_posix(path, bytes(bdata))

            write_success = True
            break
        except PermissionError as e:
            if attempt == 0:
                if sys.platform == "darwin":
                    warn(tr("mac.owner", e))
                    ensure_macos_writable(path)
                    import time
                    time.sleep(0.5)
                    continue
                warn(tr("file.busy", e))
                if confirmed(tr("file.terminate")):
                    terminate_processes(["Antigravity", "Antigravity IDE", "antigravity", "antigravity-ide", "language_server"])
                    import time
                    time.sleep(1.5)
                    continue
            err(tr("write.denied", e))
            if sys.platform == "darwin":
                hint(tr("mac.rerun"))
            handle_patch_failure()
            return
        except OSError as e:
            # 以防出现不属于 PermissionError 的 EPERM —— 同样给出 sudo/标志相关提示
            if e.errno in (errno.EPERM, errno.EACCES) and attempt == 0 and sys.platform == "darwin":
                warn(tr("mac.owner", e))
                ensure_macos_writable(path)
                import time
                time.sleep(0.5)
                continue
            err(tr("write.error", e))
            handle_patch_failure()
            return
        except Exception as e:
            err(tr("write.error", e))
            handle_patch_failure()
            return

    if not write_success:
        handle_patch_failure()
        return

    hash_after = file_hash(path)
    resign_macos_bundle(path)
    resign_macos_binary(path)
    print()
    step(tr("app.patch"), True, matched_gate.desc)
    print()
    panel_rows = [
        (tr("panel.target"), os.path.basename(path)),
        (tr("panel.rule"), f"{matched_gate.desc} @ 0x{off:x}"),
    ]
    if hash_before and hash_after:
        panel_rows.append((tr("panel.before"), f"{hash_before[:8]}...{hash_before[56:]}"))
        panel_rows.append((tr("panel.after"), f"{hash_after[:8]}...{hash_after[56:]}"))
    print_panel(tr("patch.done"), panel_rows)
    hint(tr("app.restart"))


def _restore_problem(path, bak):
    """检查旧备份能否用于当前安装，失败时保留两个文件。"""
    if os.path.islink(path) or os.path.islink(bak) or not os.path.isfile(bak):
        return tr("restore.regular")

    status, gate = get_status(path)
    if status != "patched":
        return tr("restore.wrong_state")
    original, original_gate = get_status(bak)
    if original != "unpatched" or original_gate is not gate:
        return tr("restore.unverified")

    # macOS 的重新签名还会改变签名区，不能要求签名区逐字节一致。
    if sys.platform == "darwin":
        return ""
    try:
        with _mapped(path) as current, _mapped(bak) as saved:
            if len(current) != len(saved):
                return tr("restore.size")
            _, start = gate.find(current)
            _, saved_start = gate.find(saved)
            if start != saved_start:
                return tr("restore.mismatch")
            # 分块比较补丁范围之外的全部字节，避免恢复同大小的旧构建。
            for left, right in ((0, start), (start + len(gate.fix), len(current))):
                for pos in range(left, right, 1024 * 1024):
                    end = min(pos + 1024 * 1024, right)
                    if current[pos:end] != saved[pos:end]:
                        return tr("restore.mismatch")
    except (OSError, LookupError) as e:
        return tr("restore.compare", e)
    return ""


def do_restore_manager(path):
    from patcher.cli import confirmed

    if not os.path.isfile(path):
        err(tr("file.invalid", path))
        return

    bak = path + BAK_EXT
    if not os.path.exists(bak):
        warn(tr("backup.none", os.path.basename(path)))
        return

    problem = _restore_problem(path, bak)
    if problem:
        warn(problem)
        hint(tr("restore.refused"))
        return

    if is_locked(path):
        err(tr("app.close"))
        return

    if not confirmed(tr("restore.app")):
        hint(tr("restore.cancelled"))
        return

    hash_before = file_hash(path)
    try:
        if os.name == "nt":
            shutil.copy2(bak, path)
        else:
            # 将备份读入内存
            with open(bak, "rb") as f:
                bak_data = f.read()

            # 使用备份的元数据进行原子替换
            atomic_replace_posix(path, bak_data, meta_source=bak)

        fix_posix_permissions(path)
    except Exception as e:
        err(tr("restore.error", e))
        return

    hash_after = file_hash(path)
    resign_macos_bundle(path)
    resign_macos_binary(path)
    print()
    panel_rows = [(tr("panel.target"), os.path.basename(path))]
    if hash_before and hash_after and hash_before != hash_after:
        panel_rows.append((tr("panel.before"), f"{hash_before[:8]}...{hash_before[56:]}"))
        panel_rows.append((tr("panel.after"), f"{hash_after[:8]}...{hash_after[56:]}"))
    print_panel(tr("restore.done"), panel_rows)
