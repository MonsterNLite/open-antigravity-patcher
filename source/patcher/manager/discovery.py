import glob
import json
import os
import shutil
import struct
import sys

from packaging.version import InvalidVersion, Version


# 只读取 ASAR 的目录和根 package.json，不解包应用。
_MAX_ASAR_HEADER = 32 * 1024 * 1024
_MAX_PACKAGE_JSON = 1024 * 1024

# Windows x64 安装中经 Authenticode 验证、签名者为 Google LLC 的
# language_server.exe 样本。仅供只读检查比对，不能据此判定补丁兼容性。
VERIFIED_BUILDS = {
    "2d697d329d0653b2cc0252898e2bf59e877d977aa9e53e554c89f8a6dc91073c": ("2.42.0", "Windows x64"),
}


def clean_path(raw_path):
    return raw_path.strip().strip('"').strip("'")


def _dedup_newest(paths):
    """优先选择版本最高的完整安装，避免旧副本因修改时间较新而被选中。"""
    candidates = {}
    for p in paths:
        if not p or not os.path.isfile(p):
            continue
        key = os.path.normcase(os.path.realpath(p))
        if key in candidates:
            continue
        try:
            mtime = os.path.getmtime(p)
        except OSError:
            continue  # 自动更新期间目录可能已被移走
        try:
            version = Version(get_antigravity_version(p) or "")
        except InvalidVersion:
            version = Version("0")
        candidates[key] = (version, mtime, p)
    return [p for _, _, p in sorted(candidates.values(), reverse=True)]


def _win_candidate_roots():
    out = []
    for var in ("LOCALAPPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)", "ProgramData", "APPDATA"):
        p = os.environ.get(var)
        if not p:
            continue
        out.append(os.path.join(p, "Programs"))
        out.append(p)
    up = os.environ.get("USERPROFILE", "")
    if up:
        out.append(os.path.join(up, "scoop", "apps"))
    scoop = os.environ.get("SCOOP", "")
    if scoop:
        out.append(os.path.join(scoop, "apps"))

    # 注册表
    try:
        import winreg
        hives = [(winreg.HKEY_CURRENT_USER, 'HKCU'), (winreg.HKEY_LOCAL_MACHINE, 'HKLM')]
        subkeys = [
            r'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall',
            r'SOFTWARE\Wow6432Node\Microsoft\Windows\CurrentVersion\Uninstall'
        ]
        for hive, _ in hives:
            for subkey in subkeys:
                try:
                    with winreg.OpenKey(hive, subkey) as key:
                        info_key = winreg.QueryInfoKey(key)
                        for i in range(info_key[0]):
                            try:
                                name = winreg.EnumKey(key, i)
                                with winreg.OpenKey(key, name) as sub:
                                    disp = ''
                                    try:
                                        disp, _ = winreg.QueryValueEx(sub, 'DisplayName')
                                    except OSError:
                                        pass
                                    if disp and 'antigravity' in disp.lower():
                                        try:
                                            loc, _ = winreg.QueryValueEx(sub, 'InstallLocation')
                                            if loc:
                                                out.append(loc)
                                        except OSError:
                                            pass
                            except OSError:
                                pass
                except OSError:
                    pass
    except ImportError:
        pass

    return [p for p in out if p and os.path.isdir(p)]


def _posix_candidate_roots():
    from patcher.utils.file import get_posix_invoking_user_home
    user_home = get_posix_invoking_user_home()
    out = ["/opt", "/usr/share", "/usr/lib", "/usr/local/share", "/usr/local/lib"]
    if sys.platform == "darwin":
        out.append("/Applications")
        if user_home:
            out.append(os.path.join(user_home, "Applications"))
        else:
            out.append(os.path.expanduser("~/Applications"))

    if user_home:
        out.append(os.path.join(user_home, ".local/share"))
    else:
        out.append(os.path.expanduser("~/.local/share"))
    return [p for p in out if p and os.path.isdir(p)]


def find_manager_binary():
    """查找 language_server 程序文件（Windows 上为 language_server.exe）。"""
    rel = os.path.join("resources", "bin", "language_server" + (".exe" if os.name == "nt" else ""))
    cands = []
    # PATH 上也可能有其他产品的同名程序，不能直接采用。
    path_hit = shutil.which("language_server")
    if (path_hit and os.path.basename(path_hit).lower() in ("language_server", "language_server.exe")
            and get_antigravity_version(path_hit)):
        cands.append(path_hit)
    roots = _win_candidate_roots() if os.name == "nt" else _posix_candidate_roots()
    for root in roots:
        pattern = os.path.join(glob.escape(root), "*ntigravity*")
        cands.extend(glob.glob(os.path.join(pattern, rel)))
        cands.extend(glob.glob(os.path.join(pattern, "*", rel)))
        if sys.platform == "darwin":
            cands.extend(glob.glob(os.path.join(pattern + ".app", "Contents", "Resources", "bin", "language_server")))
        cands.append(os.path.join(root, rel))

    deduped = _dedup_newest(cands)
    return deduped[0] if deduped else ""


def resolve_manager_path(raw_path):
    if not raw_path:
        return ""
    cleaned = clean_path(raw_path)
    if not cleaned:
        return ""
    resolved = os.path.abspath(os.path.expandvars(os.path.expanduser(cleaned)))

    binary = "language_server.exe" if os.name == "nt" else "language_server"
    if os.path.isfile(resolved):
        name = os.path.basename(resolved).lower()
        if name in ("language_server", "language_server.exe"):
            return resolved
        # 启动器和 ASAR 只用来定位相邻的服务程序，绝不能作为写入目标。
        if name in ("antigravity", "antigravity.exe"):
            candidate = os.path.join(os.path.dirname(resolved), "resources", "bin", binary)
        elif name in ("app.asar", "app1.asar"):
            candidate = os.path.join(os.path.dirname(resolved), "bin", binary)
        else:
            return ""
        return candidate if os.path.isfile(candidate) else ""

    if not os.path.isdir(resolved):
        return ""
    dirs = [("resources", "bin"), ("bin",), ()]
    if sys.platform == "darwin":
        dirs = [("Contents", "Resources", "bin"), ("Contents", "resources", "bin"),
                ("Resources", "bin")] + dirs
    for sub in dirs:
        candidate = os.path.join(resolved, *sub, binary)
        if os.path.isfile(candidate):
            return candidate
    return ""


def _read_asar_header(f):
    """解析 Electron ASAR 的两个 Pickle，先验证长度，再按声明大小读取。"""
    file_size = f.seek(0, os.SEEK_END)
    f.seek(0)
    prefix, header_size, inner_size, json_size = struct.unpack("<IIII", f.read(16))
    payload_offset = 8 + header_size
    if (prefix != 4 or header_size != inner_size + 4
            or not 0 <= header_size - 8 - json_size <= 3
            or header_size > _MAX_ASAR_HEADER or payload_offset > file_size):
        raise ValueError("无效的 ASAR 目录长度")
    header = json.loads(f.read(json_size).decode("utf-8"))
    return header, payload_offset


def read_package_json_from_asar(asar_path):
    if not asar_path:
        return None
    try:
        with open(asar_path, "rb") as f:
            header, payload_offset = _read_asar_header(f)
            entry = header["files"]["package.json"]
            offset, size = int(entry["offset"]), entry["size"]
            if offset < 0 or not isinstance(size, int) or not 0 < size <= _MAX_PACKAGE_JSON:
                return None
            if payload_offset + offset + size > f.seek(0, os.SEEK_END):
                return None
            f.seek(payload_offset + offset)
            package = json.loads(f.read(size).decode("utf-8"))
            version = package["version"]
            product = package.get("productName") or package.get("name")
            if product and (not isinstance(product, str) or "antigravity" not in product.lower()):
                return None
            if isinstance(version, str) and 0 < len(version.strip()) <= 128 and version.isprintable():
                return version.strip()
    except (OSError, ValueError, TypeError, KeyError, struct.error, OverflowError, RecursionError):
        return None
    return None


def find_asar_relative_to_manager(manager_path):
    """只在当前安装中查找元数据，避免便携版读到上层其他应用的版本。"""
    if not manager_path:
        return ""
    parent = os.path.dirname(os.path.abspath(manager_path))
    if os.path.basename(parent).lower() == "bin":
        roots = [os.path.dirname(parent), parent]
    else:
        roots = [parent, os.path.join(parent, "resources")]
    for root in roots:
        for name in ("app.asar", "app1.asar"):
            p = os.path.join(root, name)
            if os.path.isfile(p):
                return p
    return ""


def get_antigravity_version(manager_path):
    asar_path = find_asar_relative_to_manager(manager_path)
    if not asar_path:
        return None
    return read_package_json_from_asar(asar_path)
