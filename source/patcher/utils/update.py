import json
import sys
import urllib.request
import urllib.error
import webbrowser

from patcher.i18n import tr
from patcher.constants import VERSION, COLOR_CYAN, COLOR_GREEN, COLOR_YELLOW, COLOR_RED, COLOR_BOLD, COLOR_UNDERLINE
from patcher.utils.console import color, link, info, ok, warn, err, hint, _frame_border, _frame_row


GITHUB_REPO = "MonsterNLite/open-antigravity-patcher"
REPO_URL = f"https://github.com/{GITHUB_REPO}"
RELEASES_URL = f"{REPO_URL}/releases"
ISSUES_URL = f"{REPO_URL}/issues"
API_URL = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
# 上游 AvenCores 账号已注销，其 VPN 配置仓库不再可用，改为通用提示。
UPSTREAM_MIRROR_URL = "https://github.com/trustybird/AvenCores-open-antigravity-patcher"

LAST_UPDATE_RESULT = None


def get_last_update_result():
    return LAST_UPDATE_RESULT


def set_last_update_result(result):
    global LAST_UPDATE_RESULT
    LAST_UPDATE_RESULT = result


def print_network_error_warning():
    """当交互式检查更新失败时，显示网络提示与发布页。"""
    warn(tr("update.failed"))
    hint(tr("update.check_network"))
    hint(tr("update.releases", link(RELEASES_URL, RELEASES_URL, COLOR_CYAN, COLOR_UNDERLINE)))


def print_network_error_banner():
    """当更新检查因网络错误失败时，在主菜单中打印带边框的警告横幅。"""
    print(f"  {_frame_border('╔', '═', '╗', COLOR_YELLOW)}")
    print(f"  {_frame_row(color(tr('update.warning'), COLOR_YELLOW, COLOR_BOLD), accent=COLOR_YELLOW)}")
    print(f"  {_frame_row(color(tr('update.network'), COLOR_CYAN, COLOR_BOLD), accent=COLOR_YELLOW)}")
    print(f"  {_frame_row(color(tr('update.local'), COLOR_CYAN), accent=COLOR_YELLOW)}")
    print(f"  {_frame_border('╚', '═', '╝', COLOR_YELLOW)}")
    print()



def print_update_status_notice():
    """在主菜单中打印更新提示、已是最新状态，或网络错误警告横幅。"""
    if LAST_UPDATE_RESULT == "network_error":
        print_network_error_banner()
    elif LAST_UPDATE_RESULT == "no_release":
        pass  # 本仓库尚未发布 Release，静默跳过，避免误报网络错误
    elif isinstance(LAST_UPDATE_RESULT, tuple) and LAST_UPDATE_RESULT[0] == "update_available":
        _, tag, url = LAST_UPDATE_RESULT
        info(tr("update.found", color(tag, COLOR_GREEN, COLOR_BOLD), color(VERSION, COLOR_YELLOW)))
        hint(tr("download.url", color(url, COLOR_CYAN)))
        print()
    elif LAST_UPDATE_RESULT == "up_to_date":
        ok(tr("update.current", VERSION))
        print()


def _parse_version(v):
    """将形如 '1.2.6' 的版本字符串解析为整数元组。"""
    v = v.strip().lstrip("vV")
    parts = []
    for p in v.split("."):
        try:
            parts.append(int(p))
        except ValueError:
            break
    return tuple(parts)


def _fetch_latest_release(timeout=5):
    """通过 GitHub API 获取最新发布信息。

    返回 (tag, html_url)；(None, None) 表示网络错误；
    ("", "") 表示仓库暂无 Release（HTTP 404）。
    """
    req = urllib.request.Request(API_URL, headers={
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": f"OpenAGPatcher/{VERSION}",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            tag = data.get("tag_name", "")
            html_url = data.get("html_url", "")
            return tag, html_url
    except urllib.error.HTTPError as e:
        # 404 = 仓库还没有发布任何 Release，属于正常状态，不算网络错误
        if e.code == 404:
            return "", ""
        return None, None
    except Exception:
        return None, None


def check_for_updates(silent=True, timeout=5):
    """检查更新。若有可用更新则返回 True。

    silent=True 时，仅在发现更新时打印消息。
    silent=False 时，总是打印结果。
    """
    global LAST_UPDATE_RESULT
    tag, url = _fetch_latest_release(timeout=timeout)

    if tag == "":
        # 仓库存在但尚无 Release
        LAST_UPDATE_RESULT = "no_release"
        if not silent:
            hint(tr("update.none"))
        return False

    if tag is None:
        LAST_UPDATE_RESULT = "network_error"
        if not silent:
            print_network_error_warning()
        return False

    current = _parse_version(VERSION)
    latest = _parse_version(tag)

    if latest > current:
        LAST_UPDATE_RESULT = ("update_available", tag, url)
        if not silent:
            info(tr("update.found", color(tag, COLOR_GREEN, COLOR_BOLD), color(VERSION, COLOR_YELLOW)))
            hint(tr("download.url", color(url, COLOR_CYAN)))
        return True

    LAST_UPDATE_RESULT = "up_to_date"
    if not silent:
        ok(tr("update.current", VERSION))
    return False


def open_releases_page():
    """在默认浏览器中打开 GitHub 发布页面。"""
    webbrowser.open(RELEASES_URL)
    ok(tr("url.open", color(RELEASES_URL, COLOR_CYAN)))


def open_issues_page():
    """在默认浏览器中打开 GitHub issues 页面。"""
    webbrowser.open(ISSUES_URL)
    ok(tr("url.open", color(ISSUES_URL, COLOR_CYAN)))


def handle_patch_failure():
    """处理打补丁失败或未找到特征签名的情况。

    会检查更新：
    - 若有可用更新，提示打开发布页面进行安装。
    - 若已是最新版本（或没有更新），提示在 GitHub 上创建 issue。
    """
    from patcher.cli import confirmed

    print()
    info(tr("update.checking"))
    has_update = check_for_updates(silent=True)

    if has_update and isinstance(LAST_UPDATE_RESULT, tuple) and LAST_UPDATE_RESULT[0] == "update_available":
        _, tag, url = LAST_UPDATE_RESULT
        info(tr("update.found", color(tag, COLOR_GREEN, COLOR_BOLD), color(VERSION, COLOR_YELLOW)))
        hint(tr("download.url", color(url, COLOR_CYAN)))
        if confirmed(tr("update.ask")):
            webbrowser.open(url or RELEASES_URL)
            ok(tr("url.open", color(url or RELEASES_URL, COLOR_CYAN)))
    else:
        if LAST_UPDATE_RESULT == "up_to_date":
            ok(tr("update.current", VERSION))

        hint(tr("update.issues", color(ISSUES_URL, COLOR_CYAN)))
        if confirmed(tr("update.report")):
            webbrowser.open(ISSUES_URL)
            ok(tr("url.open", color(ISSUES_URL, COLOR_CYAN)))
