import sys
import os

from patcher.constants import VERSION
from patcher.i18n import LANGUAGES, configure_language, get_language, tr
from patcher.utils.admin import is_admin, run_as_admin
from patcher.utils.console import setup_console
from patcher.utils.update import ISSUES_URL
from patcher.cli import run_cli, run_manager_check, confirmed


def print_help():
    print(f"Open AG Patcher v{VERSION}   ·   " + tr("language.active", LANGUAGES[get_language()]))
    print("  [path]                    " + tr("help.menu"))
    print("  --check [path]            " + tr("help.check"))
    print("  --lang auto|zh-CN|zh-TW|en|ru")
    print("                            " + tr("language.help"))
    print("  --version                 " + tr("help.version"))


if __name__ == "__main__":
    setup_console()
    try:
        args = configure_language(sys.argv[1:])
    except ValueError:
        print(tr("language.invalid"), file=sys.stderr)
        sys.exit(2)
    if args[:1] == ["--check"]:
        sys.exit(run_manager_check(args[1:]))
    if args in (["--help"], ["-h"]):
        print_help()
        sys.exit(0)
    if args == ["--version"]:
        print(f"Open AG Patcher v{VERSION}")
        sys.exit(0)

    if os.name == "nt" and os.environ.get("SKIP_ELEVATION") != "1" and not is_admin():
        if run_as_admin():
            sys.exit(0)
        else:
            print("  [!] " + tr("elevate.failed"))
    elif os.name == "posix" and not is_admin():
        print("  [!] " + tr("elevate.needed"))
        if confirmed(tr("elevate.ask")):
            try:
                command = ["sudo", sys.executable]
                if not getattr(sys, "frozen", False):
                    command.append(sys.argv[0])
                os.execvp("sudo", command + ["--lang", get_language(), *args])
            except Exception as e:
                print("  [!] " + tr("elevate.error", e))
                sys.exit(1)
        else:
            from patcher.constants import COLOR_YELLOW
            from patcher.utils.console import color
            print(color("  [!] " + tr("elevate.continue"), COLOR_YELLOW))
            print()

    try:
        run_cli(args)
    except KeyboardInterrupt:
        print("\n  [i] " + tr("exit"))
        sys.exit(0)
    except (PermissionError, OSError) as e:
        # 防止出现截图里那种未处理的 traceback
        # （备份 language_server.agybak -> Errno 1 Operation not permitted）：
        # 不再显示 "Failed to execute script 'main'"，而是给出易懂的提示。
        print("\n  [!] " + tr("error.filesystem", e))
        import sys as _sys

        if _sys.platform == "darwin":
            print("  [i] " + tr("mac.blocked"))
            print("  [i] " + tr("mac.restart"))
            print("        " + tr("mac.command"))
            print("  [i] " + tr("mac.flags"))
            print("        ls -lO /Applications/Antigravity.app/Contents/resources/bin/language_server")
        else:
            print("  [i] " + tr("permission.required"))
        sys.exit(1)
    except Exception as e:
        print("\n  [!] " + tr("error.unexpected", e))
        print("  [i] " + tr("error.report", ISSUES_URL))
        sys.exit(1)
