import os
import sys
import webbrowser
import locale

from patcher.i18n import LANGUAGES, get_language, set_language, tr
from patcher.constants import (
    COLOR_CYAN,
    COLOR_GREEN,
    COLOR_YELLOW,
    COLOR_RED,
    COLOR_BOLD,
    COLOR_DIM,
    COLOR_UNDERLINE,
    DOWNLOAD_URL,
    MIN_ANTIGRAVITY_VERSION,
    VERSION,
)
from patcher.utils.console import (
    color,
    link,
    clear_screen,
    print_banner,
    print_menu_section,
    print_menu_row,
    print_menu_divider,
    print_menu_footer,
    info,
    hint,
    ok,
    warn,
    err,
    cancel,
    _visible_len,
)

from patcher.utils.file import file_hash, file_size, format_bytes
from patcher.utils.update import GITHUB_REPO, REPO_URL, check_for_updates, print_update_status_notice

from patcher.ide.discovery import (
    find_install_root,
    find_main_js,
    get_ag_version,
    resolve_target_path,
)
from patcher.ide.patcher import is_already_patched, do_patch, do_restore
from patcher.agy.discovery import find_agy_binary, resolve_agy_path
from patcher.agy.patcher import get_status as get_agy_status, do_patch_agy, do_restore_agy

from patcher.manager.discovery import (
    VERIFIED_BUILDS, find_manager_binary, resolve_manager_path, find_asar_relative_to_manager,
)
from patcher.manager.patcher import (
    BAK_EXT as MANAGER_BAK_EXT,
    VersionStatus,
    check_antigravity_version,
    get_status as get_manager_status,
    do_patch_manager,
    do_restore_manager,
)

from patcher.vscode.discovery import (
    find_extension_js,
    resolve_extension_path,
    find_gemini_antigravity_binary,
    describe_gemini_binary_path,
)
from patcher.vscode.patcher import (
    is_already_patched as is_vscode_patched,
    do_patch_vscode,
    do_restore_vscode,
)


def pause(prompt=None):
    if prompt is None:
        prompt = "  " + tr("menu.pause")
    print(color(prompt, COLOR_DIM), end="", flush=True)
    if os.name == "nt":
        import msvcrt
        try:
            while msvcrt.kbhit():
                msvcrt.getch()
            while True:
                ch = msvcrt.getch()
                if ch in (b"\r", b"\n"):
                    break
        except Exception:
            input()
    else:
        try:
            import tty
            import termios
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(fd)
                while True:
                    ch = sys.stdin.read(1)
                    if ch in ("\r", "\n"):
                        break
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        except Exception:
            input()
    print()



def print_launch_examples():
    script_name = os.path.basename(sys.argv[0]) or "main.py"
    cmd = script_name if getattr(sys, "frozen", False) else f"python {script_name}"
    windows_example = f'{cmd} "C:\\Path\\To\\Antigravity IDE"'
    macos_example = f'{cmd} "/Applications/Antigravity IDE.app"'
    linux_example = f'{cmd} "/usr/share/antigravity-ide"'

    hint(tr("path.usage"))
    print(f"      Windows: {color(windows_example, COLOR_YELLOW)}")
    print(f"      macOS:   {color(macos_example, COLOR_YELLOW)}")
    print(f"      Linux:   {color(linux_example, COLOR_YELLOW)}")


def print_path_examples():
    windows_path = r"C:\Users\Name\AppData\Local\Programs\Antigravity IDE"
    app_path = r"%LOCALAPPDATA%\Programs\antigravity\Antigravity.exe"
    macos_path = "/Applications/Antigravity IDE.app"
    linux_path = "/usr/share/antigravity-ide"

    hint(tr("path.examples"))
    print(f"      Windows: {color(windows_path, COLOR_YELLOW)}")
    print(f"      App:     {color(app_path, COLOR_YELLOW)}")
    print(f"      macOS:   {color(macos_path, COLOR_YELLOW)}")
    print(f"      Linux:   {color(linux_path, COLOR_YELLOW)}")


def _read_console_line(prompt):
    print(prompt, end="", flush=True)

    stdin_buffer = getattr(sys.stdin, "buffer", None)
    if stdin_buffer is None:
        return sys.stdin.readline().rstrip("\r\n")

    raw = stdin_buffer.readline()
    if not raw:
        return ""

    encodings = [
        sys.stdin.encoding,
        locale.getpreferredencoding(False),
        "utf-8",
        "cp1251",
        "latin-1",
    ]
    for encoding in [e for e in encodings if e]:
        try:
            return raw.decode(encoding).rstrip("\r\n")
        except UnicodeDecodeError:
            pass

    return raw.decode("utf-8", errors="replace").rstrip("\r\n")


def prompt_yn(question):
    question = question.rstrip()
    yes, no = color(tr("dialog.yes"), COLOR_GREEN), color(tr("dialog.no"), COLOR_RED)
    prompt = f"  [?] {question} ({yes} / {no}) > "
    return _read_console_line(prompt).strip().lower()


def confirmed(question):
    """当用户回答 'y' 时返回 True。"""
    return prompt_yn(question) in ("y", "yes", "\u0434", "\u0434\u0430", "\u662f")


def resolve_installation(raw):
    """按实际文件名区分桌面版、IDE 和 CLI。无效路径不回退到其他安装。"""
    manager = resolve_manager_path(raw)
    if manager:
        return "", manager, ""
    ide = resolve_target_path(raw)
    if os.path.isfile(ide) and os.path.basename(ide).lower() == "main.js":
        return ide, "", ""
    agy = resolve_agy_path(raw)
    if os.path.isfile(agy) and os.path.basename(agy).lower() in ("agy", "agy.exe"):
        return "", "", agy
    return "", "", ""


def offer_download_and_block(software_name="Antigravity", target_type=None):
    err(tr("path.missing", software_name))
    err(tr("patch.blocked"))
    hint(tr("download.url", color(DOWNLOAD_URL, COLOR_CYAN)))
    print()
    print_menu_row("1", tr("download.open"), DOWNLOAD_URL, COLOR_GREEN)
    print_menu_row("2", tr("path.browse", software_name), tr('path.manual'), COLOR_CYAN)
    print_menu_row("0", tr("menu.return"), "", COLOR_RED)
    print()

    action = input(color("  " + tr("menu.choose") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
    if action == "1":
        webbrowser.open(DOWNLOAD_URL)
        ok(tr("url.open", color(DOWNLOAD_URL, COLOR_CYAN)))
        return None
    elif action == "2":
        print()
        hint(tr("path.enter", software_name))
        print_path_examples()
        raw = input(color("\n  " + tr("path.prompt", software_name) + " ", COLOR_CYAN, COLOR_BOLD)).strip()
        if raw:
            if target_type == "ide" or software_name == "Antigravity IDE":
                new_path = resolve_target_path(raw)
                if new_path and os.path.isdir(new_path):
                    new_path = find_main_js(new_path)
                if os.path.isfile(new_path) and os.path.basename(new_path).lower() == "main.js":
                    ok(tr("path.updated", software_name))
                    return new_path
                else:
                    err(tr("path.no_main", software_name))
            elif target_type == "manager" or software_name in ("Antigravity 2.0", "Antigravity App"):
                new_path = resolve_manager_path(raw)
                if new_path and os.path.isfile(new_path):
                    ok(tr("path.updated", software_name))
                    return new_path
                else:
                    err(tr("path.no_service", software_name))
            elif target_type == "agy" or software_name == "Antigravity CLI":
                _, _, new_path = resolve_installation(raw)
                if new_path:
                    ok(tr("path.updated", software_name))
                    return new_path
                else:
                    err(tr("path.unrecognized", software_name))
            else:
                p = next((hit for hit in resolve_installation(raw) if hit), "")
                if p and os.path.exists(p):
                    ok(tr("path.saved"))
                    return p
                else:
                    err(tr("path.invalid"))
        return None
    else:
        cancel(tr("cancel"))
        return None


def _kv(label, value_text, value_color):
    """格式化的键/值对，标签列对齐（按显示宽度补齐，兼容中文）。"""
    width = max(8, _visible_len(tr("field.metadata")), _visible_len(tr("field.patch")))
    pad = max(1, width + 1 - _visible_len(label))
    print(f"      {label}{' ' * pad}{color(value_text, value_color)}")


def _print_binary_status(status):
    if status == "patched":
        _kv(tr("field.patch"), tr("state.patched"), COLOR_YELLOW)
    elif status == "unpatched":
        _kv(tr("field.patch"), tr("state.original"), COLOR_GREEN)
    else:
        _kv(tr("field.patch"), tr("state.unknown"), COLOR_YELLOW)


def print_manager_info(path, detailed=False):
    """桌面版菜单和 --check 共用同一套状态判断。"""
    print_menu_section(tr("check.title") if detailed else "ANTIGRAVITY APP")
    _kv(tr("field.target"), path or tr("state.missing"), COLOR_CYAN)
    if not path or not os.path.isfile(path):
        _kv(tr("field.status"), tr("check.no_service"), COLOR_YELLOW)
        return 1

    asar = find_asar_relative_to_manager(path)
    version_status, version = check_antigravity_version(asar)
    version_ok = version_status == VersionStatus.OK
    _kv(tr("field.version"), version or tr("state.undetected"), COLOR_GREEN if version_ok else COLOR_YELLOW)
    if version_status == VersionStatus.TOO_OLD:
        hint(tr("check.minimum", MIN_ANTIGRAVITY_VERSION))
    elif version_status == VersionStatus.PARSE_ERROR:
        warn(tr("check.bad_version"))
    if detailed:
        _kv(tr("field.metadata"), asar or tr("check.no_asar"), COLOR_CYAN)
    _kv(tr("field.size"), format_bytes(file_size(path)), COLOR_CYAN)

    status, _ = get_manager_status(path)
    if status == "unreadable":
        _kv(tr("field.status"), tr("check.unreadable"), COLOR_RED)
        return 1
    _print_binary_status(status)

    if os.path.isfile(path + MANAGER_BAK_EXT):
        _kv(tr("field.backup"), tr("check.backup"), COLOR_YELLOW)
    elif detailed:
        _kv(tr("field.backup"), tr("state.none"), COLOR_DIM)

    if detailed:
        digest = file_hash(path)
        if not digest:
            err(tr("check.no_hash"))
            return 1
        _kv("SHA-256:", digest, COLOR_CYAN)
        build = VERIFIED_BUILDS.get(digest)
        if build:
            sample_version, platform = build
            _kv(tr("field.match"), tr("check.match", platform, sample_version), COLOR_GREEN)
            if version and version != sample_version:
                warn(tr("check.mismatch"))
                return 2
        else:
            _kv(tr("field.match"), tr("check.unknown"), COLOR_DIM)
    return 0 if version_ok and status in ("patched", "unpatched") else 2


def run_manager_check(args):
    """在提权、检查更新和交互菜单之前执行。显式路径无效时不改查其他安装。"""
    if len(args) > 1 or (args and args[0] in ("-h", "--help")):
        print(tr("check.usage"))
        return 0 if len(args) == 1 else 2
    path = resolve_manager_path(args[0]) if args else find_manager_binary()
    return print_manager_info(path, detailed=True)


def print_target_info(main_js_path, manager_path="", agy_path="", vscode_path="", vscode_agy_path="", show_search_line=False):
    if show_search_line:
        info(tr("search.start"))

    # 1. Antigravity IDE 信息
    print_menu_section("ANTIGRAVITY IDE")
    _kv(tr("field.target"), main_js_path if main_js_path else tr("state.missing"), COLOR_CYAN)
    if main_js_path and os.path.exists(main_js_path):
        try:
            with open(main_js_path, "r", encoding="utf-8") as f:
                content = f.read()
            _kv(tr("field.status"), tr("state.found"), COLOR_GREEN)
            patched = is_already_patched(content)
            _kv(tr("field.patch"), tr("state.patched") if patched else tr("state.original"),
                COLOR_YELLOW if patched else COLOR_GREEN)
        except Exception:
            _kv(tr("field.status"), tr("state.unreadable"), COLOR_RED)
            _kv(tr("field.patch"), tr("state.unreadable"), COLOR_RED)

        ver_str, _ = get_ag_version(main_js_path)
        _kv(tr("field.version"), ver_str if ver_str else tr("state.undetected"),
            COLOR_GREEN if ver_str else COLOR_YELLOW)

        size = file_size(main_js_path)
        _kv(tr("field.size"), format_bytes(size), COLOR_GREEN if size > 0 else COLOR_YELLOW)
    else:
        _kv(tr("field.status"), tr("state.missing"), COLOR_RED)

    print()

    # 2. Antigravity 桌面版信息
    print_manager_info(manager_path)
    print()

    # 3. Antigravity CLI 信息
    print_menu_section("ANTIGRAVITY CLI")
    _kv(tr("field.target"), agy_path if agy_path else tr("state.missing"), COLOR_CYAN)
    if agy_path and os.path.isfile(agy_path):
        _kv(tr("field.status"), tr("state.found"), COLOR_GREEN)
        _print_binary_status(get_agy_status(agy_path)[0])
        size = file_size(agy_path)
        _kv(tr("field.size"), format_bytes(size), COLOR_GREEN if size > 0 else COLOR_YELLOW)
    else:
        _kv(tr("field.status"), tr("state.missing"), COLOR_YELLOW)

    print()

    # 4. Antigravity VS Code 扩展信息（extension.js + agy 二进制文件）
    print_menu_section(tr("status.extension"))
    _kv(tr("field.target"), vscode_path if vscode_path else tr("state.missing"), COLOR_CYAN)
    if vscode_path and os.path.isfile(vscode_path):
        _kv(tr("field.status"), tr("state.found"), COLOR_GREEN)
        try:
            with open(vscode_path, "r", encoding="utf-8") as f:
                content = f.read()
            patched = is_vscode_patched(content)
            _kv(tr("field.patch"), tr("state.patched") if patched else tr("state.original"),
                COLOR_YELLOW if patched else COLOR_GREEN)
        except Exception:
            _kv(tr("field.patch"), tr("state.unreadable"), COLOR_RED)
        size = file_size(vscode_path)
        _kv(tr("field.size"), format_bytes(size), COLOR_GREEN if size > 0 else COLOR_YELLOW)
    else:
        _kv(tr("field.status"), tr("state.missing"), COLOR_YELLOW)

    print()

    _kv(tr("field.agy"), vscode_agy_path if vscode_agy_path else tr("state.missing"), COLOR_CYAN)
    if vscode_agy_path and os.path.isfile(vscode_agy_path):
        _kv(tr("field.status"), tr("state.found"), COLOR_GREEN)
        _print_binary_status(get_agy_status(vscode_agy_path)[0])
        size = file_size(vscode_agy_path)
        _kv(tr("field.size"), format_bytes(size), COLOR_GREEN if size > 0 else COLOR_YELLOW)
    else:
        _kv(tr("field.status"), tr("state.missing"), COLOR_YELLOW)


def show_about():
    clear_screen()
    print_banner()
    print_menu_section(tr("about.title"))
    print()
    print(f"  {color('Open AG Patcher', COLOR_BOLD, COLOR_CYAN)} v{VERSION}")
    print("  " + tr("about.intro"))
    print("  " + tr("about.products"))
    print("  " + tr("about.check"))
    print()
    hint(tr("about.features"))
    print("   • " + tr("about.ide", color(tr('menu.ide'), COLOR_GREEN)))
    print("   • " + tr("about.app", color('Antigravity App', COLOR_GREEN)))
    print("   • " + tr("about.cli", color(tr('about.cli_label'), COLOR_GREEN)))
    print("   • " + tr("about.backup", color(tr('about.restore'), COLOR_GREEN)))
    print()
    hint(tr("about.author_links"))
    tg_main = link("https://t.me/avencoresyt", "t.me/avencoresyt", COLOR_CYAN, COLOR_UNDERLINE)
    tg_chat = link("https://t.me/avencoreschat", "t.me/avencoreschat", COLOR_CYAN, COLOR_UNDERLINE)
    yt = link("https://youtube.com/@avencores", "youtube.com/@avencores", COLOR_CYAN, COLOR_UNDERLINE)
    vk = link("https://vk.ru/avencoresreuploads", "vk.ru/avencoresreuploads", COLOR_CYAN, COLOR_UNDERLINE)
    dz = link("https://dzen.ru/avencores", "dzen.ru/avencores", COLOR_CYAN, COLOR_UNDERLINE)
    attr_link = link("https://github.com/QNIX-Dev/eligibility-antigravity-patcher", "eligibility-antigravity-patcher", COLOR_CYAN, COLOR_UNDERLINE)

    print("   • " + tr("about.author", color('AvenCores', COLOR_YELLOW)))
    print("   • " + tr("about.telegram", tg_main, tg_chat))
    print(f"   • YouTube:  {yt}")
    print(f"   • VK:       {vk}")
    print(f"   • Dzen:     {dz}")
    print()
    hint(tr("about.repository"))
    print(f"   • {link(REPO_URL, GITHUB_REPO, COLOR_CYAN, COLOR_UNDERLINE)}")
    print()
    hint(tr("about.license"))
    print("   • " + tr("about.credit", attr_link))
    print()
    hint(tr("about.zh"))
    zh_repo = link("https://github.com/iosmers/open-antigravity-patcher-zh", "iosmers/open-antigravity-patcher-zh", COLOR_CYAN, COLOR_UNDERLINE)
    print("   • " + tr("about.zh_repo", zh_repo))
    hint(tr("trans.original"))
    original = "AvenCores/open-antigravity-patcher"
    mirror = "trustybird/AvenCores-open-antigravity-patcher"
    print("   • " + tr("about.original", link(f"https://github.com/{original}", original, COLOR_YELLOW)))
    print("   • " + tr("about.mirror", link(f"https://github.com/{mirror}", mirror, COLOR_YELLOW)))



def redraw_main_screen(main_js_path, manager_path="", agy_path="", vscode_path="", vscode_agy_path="", show_search_line=False):

    clear_screen()
    print_banner()
    print_target_info(main_js_path, manager_path, agy_path, vscode_path=vscode_path,
                      vscode_agy_path=vscode_agy_path, show_search_line=show_search_line)
    print()
    print_update_status_notice()


def set_vscode_path(new_path):
    """do_patch_vscode_flow 的回调 —— 通过 sys._getframe 更新
    run_cli 栈帧中的局部变量 vscode_path。"""
    frame = sys._getframe(2)
    if frame.f_code.co_name == "run_cli":
        frame.f_locals["vscode_path"] = new_path


def set_vscode_agy_path(new_path):
    """do_patch_vscode_flow 的回调 —— 通过 sys._getframe 更新
    run_cli 栈帧中的局部变量 vscode_agy_path。"""
    frame = sys._getframe(2)
    if frame.f_code.co_name == "run_cli":
        frame.f_locals["vscode_agy_path"] = new_path


def do_patch_vscode_flow(vscode_path, vscode_agy_path, set_js_cb=None, set_agy_cb=None):
    """通过 agy 补丁器修补 google.google-antigravity 扩展（extension.js）
    以及 ~/.gemini/bin/antigravity（agy）二进制文件。

    只有同时找到 extension.js 和 agy 二进制文件时才会执行补丁。"""
    from patcher.agy.patcher import do_patch_agy

    # --- 0. 预检查：两个文件都必须存在 ---
    if not vscode_path or not os.path.isfile(vscode_path):
        vscode_path = find_extension_js()
        if vscode_path and set_js_cb:
            set_js_cb(vscode_path)

    if not vscode_agy_path or not os.path.isfile(vscode_agy_path):
        vscode_agy_path = find_gemini_antigravity_binary()
        if vscode_agy_path and set_agy_cb:
            set_agy_cb(vscode_agy_path)

    missing = []
    if not vscode_path or not os.path.isfile(vscode_path):
        missing.append(tr("extension.required"))
    if not vscode_agy_path or not os.path.isfile(vscode_agy_path):
        missing.append(tr("extension.program", describe_gemini_binary_path()))

    if missing:
        err(tr("extension.missing"))
        for m in missing:
            err(f"  - {m}")
        hint(tr("extension.install"))
        hint(tr("extension.search"))
        hint(tr("extension.run"))
        return False

    # --- 1. 修补 extension.js ---
    do_patch_vscode(vscode_path)

    # --- 2. 用 agy 补丁器修补 ~/.gemini/bin/antigravity 二进制文件 ---
    print()
    info(tr("extension.found", color(vscode_agy_path, COLOR_CYAN)))
    do_patch_agy(vscode_agy_path)
    return True


def choose_language():
    """Change only display strings. Detected and custom paths stay in run_cli."""
    print_menu_section(tr("language.title"))
    choices = {"1": "auto", **{str(i): tag for i, tag in enumerate(LANGUAGES, 2)}}
    for number, tag in choices.items():
        name = tr("language.auto") if tag == "auto" else LANGUAGES[tag]
        print_menu_row(number, name, tag, COLOR_CYAN)
    print_menu_row("0", tr("menu.back"), "", COLOR_RED)
    print_menu_footer(tr("language.session"))
    while True:
        choice = input(color("  " + tr("menu.choose") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
        if choice in ("", "0"):
            return
        if choice in choices:
            set_language(choices[choice])
            return
        err(tr("menu.invalid"))


def run_cli(args=None):
    main_js_path = ""
    manager_path = ""
    agy_path = ""
    vscode_path = ""
    vscode_agy_path = ""
    searched = False

    # 1. 检查命令行参数
    if args is None:
        args = sys.argv[1:]
    if args:
        args = [a for a in args if a not in ("--rollback", "-r")]
        if args:
            arg = " ".join(args)
            main_js_path, manager_path, agy_path = resolve_installation(arg)
            if not any((main_js_path, manager_path, agy_path)):
                err(tr("path.bad_input", arg))
                return

    # 当前目录中的 main.js 不应阻止搜索独立安装的桌面版和 CLI。
    if not main_js_path and not manager_path and not agy_path:
        info(tr("search.start"))
        searched = True

        local = os.path.join(os.getcwd(), "main.js")
        if os.path.isfile(local):
            main_js_path = local
            info(tr("search.local"))
        else:
            ide_root = find_install_root()
            if ide_root:
                main_js_path = find_main_js(ide_root)

        manager_path = find_manager_binary()
        agy_path = find_agy_binary()

    # VS Code 扩展及其 agy 二进制文件始终会被搜索 —— 无论其他目标
    # 是否已找到（它是拥有独立目录的单独产品）。
    if not vscode_path or not vscode_agy_path:
        if not searched:
            info(tr("search.start"))
        if not vscode_path:
            vscode_path = find_extension_js()
        if not vscode_agy_path:
            vscode_agy_path = find_gemini_antigravity_binary()

    # 如果完全没有找到任何目标，则让用户在打开下载页面和手动输入路径之间选择
    if not any((main_js_path, manager_path, agy_path, vscode_path, vscode_agy_path)):
        warn(tr("search.none"))
        hint(tr("download.url", color(DOWNLOAD_URL, COLOR_CYAN)))
        print()
        print_menu_row("1", tr("download.open"), DOWNLOAD_URL, COLOR_GREEN)
        print_menu_row("2", tr("search.path"), tr("path.manual"), COLOR_CYAN)
        print_menu_row("0", tr("search.skip"), "", COLOR_YELLOW)
        print()

        act = input(color("  " + tr("menu.choose") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
        if act == "1":
            webbrowser.open(DOWNLOAD_URL)
            ok(tr("url.open", color(DOWNLOAD_URL, COLOR_CYAN)))
            print()
        elif act == "2":
            print()
            hint(tr("search.enter"))
            print_path_examples()
            raw = input(color("\n  " + tr("path.ask") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
            if raw:
                main_js_path, manager_path, agy_path = resolve_installation(raw)
                if not any((main_js_path, manager_path, agy_path)):
                    err(tr("path.bad_input", raw))

    # 启动时自动检查更新
    check_for_updates(silent=True)

    redraw_main_screen(main_js_path, manager_path, agy_path, vscode_path=vscode_path,
                       vscode_agy_path=vscode_agy_path, show_search_line=searched)

    while True:
        print_menu_section(tr("menu.patch"))
        print_menu_row("1", tr("menu.ide"), tr("menu.ide_hint"), COLOR_GREEN)
        print_menu_row("2", tr("menu.app"), tr("menu.app_hint"), COLOR_GREEN)
        print_menu_row("3", tr("menu.agy"), tr("menu.agy_hint"), COLOR_GREEN)
        print_menu_row("4", tr("menu.vscode"), tr("menu.vscode_hint"), COLOR_GREEN)

        print_menu_section(tr("menu.restore"))
        print_menu_row("5", "Antigravity IDE", tr("menu.restore_hint"), COLOR_YELLOW)
        print_menu_row("6", "Antigravity App", tr("menu.restore_app"), COLOR_YELLOW)
        print_menu_row("7", "Antigravity CLI", tr("menu.restore_hint"), COLOR_YELLOW)
        print_menu_row("8", tr("menu.extension"), tr("menu.restore_hint"), COLOR_YELLOW)

        print_menu_section(tr("menu.tools"))
        print_menu_row("9", tr("menu.updates"), tr("menu.releases"), COLOR_CYAN)
        print_menu_row("10", tr("menu.repo"), tr("menu.source"), COLOR_CYAN)
        print_menu_row("11", tr("menu.paths"), tr("menu.override"), COLOR_CYAN)
        print_menu_row("12", tr("menu.about"), tr("menu.links"), COLOR_CYAN)
        print_menu_row("13", tr("language.title"), LANGUAGES[get_language()], COLOR_CYAN)

        print()
        print_menu_row("0", tr("menu.exit"), tr("menu.exit_hint"), COLOR_RED)
        print_menu_footer(tr("menu.footer"))

        choice = input(color("\n  " + tr("menu.choose") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
        print()

        if choice == "0":
            return

        # 输入为空 —— 不退出，只是重绘菜单
        if choice == "":
            redraw_main_screen(main_js_path, manager_path, agy_path, vscode_path,
                               vscode_agy_path, show_search_line=searched)
            continue

        valid_choices = {str(i) for i in range(1, 14)}
        if choice not in valid_choices:
            err(tr("menu.invalid"))
            print()
            pause()
            redraw_main_screen(main_js_path, manager_path, agy_path, vscode_path,
                               vscode_agy_path, show_search_line=searched)
            continue

        handled = True
        clear_screen()
        print_banner()

        if choice == "1":
            if main_js_path and os.path.isfile(main_js_path):
                do_patch(main_js_path, show_search_line=searched)
            else:
                new_p = offer_download_and_block("Antigravity IDE", target_type="ide")
                if new_p:
                    main_js_path = new_p
                    searched = False
                    do_patch(main_js_path, show_search_line=searched)
        elif choice == "2":
            if manager_path and os.path.isfile(manager_path):
                do_patch_manager(manager_path)
            else:
                new_p = offer_download_and_block("Antigravity App", target_type="manager")
                if new_p:
                    manager_path = new_p
                    searched = False
                    do_patch_manager(manager_path)
        elif choice == "3":
            if agy_path and os.path.isfile(agy_path):
                do_patch_agy(agy_path)
            else:
                new_p = offer_download_and_block("Antigravity CLI", target_type="agy")
                if new_p:
                    agy_path = new_p
                    searched = False
                    do_patch_agy(agy_path)
        elif choice == "4":
            do_patch_vscode_flow(vscode_path, vscode_agy_path,
                                 set_js_cb=set_vscode_path, set_agy_cb=set_vscode_agy_path)
        elif choice == "5":
            if main_js_path:
                do_restore(main_js_path, show_search_line=searched)
            else:
                err(tr("missing.ide"))
        elif choice == "6":
            if manager_path:
                do_restore_manager(manager_path)
            else:
                err(tr("missing.app"))
        elif choice == "7":
            if agy_path:
                do_restore_agy(agy_path)
            else:
                err(tr("missing.agy"))
        elif choice == "8":
            if vscode_path:
                do_restore_vscode(vscode_path)
            else:
                err(tr("missing.extension"))
        elif choice == "9":
            check_for_updates(silent=False)
        elif choice == "10":
            print_target_info(main_js_path, manager_path, agy_path, vscode_path=vscode_path,
                              vscode_agy_path=vscode_agy_path, show_search_line=searched)
            print()
            if confirmed(tr("repo.confirm")):
                webbrowser.open(REPO_URL)
                ok(tr("url.open", color(REPO_URL, COLOR_CYAN)))
            else:
                cancel(tr("cancel"))
        elif choice == "11":
            while True:
                redraw_main_screen(main_js_path, manager_path, agy_path, vscode_path,
                                   vscode_agy_path, show_search_line=searched)
                print_menu_section(tr("menu.paths"))
                print_menu_row("1", tr("paths.ide"), tr("paths.ide_hint"), COLOR_GREEN)
                print_menu_row("2", tr("paths.app"), tr("paths.app_hint"), COLOR_GREEN)
                print_menu_row("3", tr("paths.cli"), tr("paths.cli_hint"), COLOR_GREEN)
                print_menu_row("4", tr("paths.ext"), tr("paths.ext_hint"), COLOR_GREEN)
                print_menu_row("5", tr("paths.binary"), tr("paths.binary_hint"), COLOR_GREEN)
                print()
                print_menu_row("0", tr("menu.back"), tr("menu.back_hint"), COLOR_RED)
                print_menu_footer(tr("paths.unchanged"))

                sub_choice = input(color("\n  " + tr("menu.choose") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                if sub_choice == "0":
                    handled = False
                    break

                if sub_choice == "1":
                     print()
                     hint(tr("paths.enter_ide"))
                     print_path_examples()
                     raw = input(color("\n  " + tr("paths.prompt_ide") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                     if raw:
                         new_path = resolve_target_path(raw)
                         if new_path and os.path.exists(new_path):
                             if os.path.isdir(new_path):
                                 new_path = find_main_js(new_path)
                             if os.path.isfile(new_path) and os.path.basename(new_path).lower() == "main.js":
                                 main_js_path = new_path
                                 searched = False
                                 ok(tr("paths.saved_ide"))
                             else:
                                 err(tr("paths.bad_ide"))
                         else:
                             err(tr("paths.not_found"))
                     print()
                     pause()
                elif sub_choice == "2":
                     print()
                     hint(tr("paths.enter_app"))
                     print_path_examples()
                     raw = input(color("\n  " + tr("paths.prompt_app") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                     if raw:
                         new_path = resolve_manager_path(raw)
                         if new_path and os.path.isfile(new_path):
                             manager_path = new_path
                             searched = False
                             ok(tr("paths.saved_app"))
                         else:
                             err(tr("paths.bad_app"))
                     print()
                     pause()
                elif sub_choice == "3":
                     print()
                     hint(tr("paths.enter_agy"))
                     print_path_examples()
                     raw = input(color("\n  " + tr("paths.prompt_agy") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                     if raw:
                         _, _, new_path = resolve_installation(raw)
                         if new_path:
                             agy_path = new_path
                             searched = False
                             ok(tr("paths.saved_agy"))
                         else:
                             err(tr("paths.bad_agy"))
                     print()
                     pause()
                elif sub_choice == "4":
                     print()
                     hint(tr("paths.enter_ext"))
                     hint(tr("paths.ext_root"))
                     raw = input(color("\n  " + tr("paths.prompt_ext") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                     if raw:
                         new_path = resolve_extension_path(raw)
                         if new_path and os.path.isfile(new_path):
                             vscode_path = new_path
                             searched = False
                             ok(tr("paths.saved_ext"))
                         else:
                             err(tr("paths.bad_ext"))
                     print()
                     pause()
                elif sub_choice == "5":
                     print()
                     hint(tr("paths.enter_binary"))
                     hint(tr("paths.other_binary", describe_gemini_binary_path()))
                     raw = input(color("\n  " + tr("paths.prompt_binary") + " ", COLOR_CYAN, COLOR_BOLD)).strip()
                     if raw:
                         new_path = resolve_agy_path(raw)
                         if new_path and os.path.isfile(new_path):
                             vscode_agy_path = new_path
                             searched = False
                             ok(tr("paths.saved_binary"))
                         else:
                             err(tr("paths.bad_binary"))
                     print()
                     pause()
            handled = True
        elif choice == "12":
            show_about()
        elif choice == "13":
            choose_language()
            handled = False

        print()

        if handled:
            pause()
        redraw_main_screen(main_js_path, manager_path, agy_path, vscode_path,
                           vscode_agy_path, show_search_line=searched)
