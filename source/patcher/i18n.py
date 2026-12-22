"""Language selection and static translations for the console and frozen app."""

import locale
import os
import re
import subprocess
import sys

from patcher.locales import en, ru, zh_cn, zh_tw


LANGUAGES = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English", "ru": "Русский"}
CATALOGS = {
    "zh-CN": zh_cn.MESSAGES,
    "zh-TW": zh_tw.MESSAGES,
    "en": en.MESSAGES,
    "ru": ru.MESSAGES,
}
_language = None


def normalize_language(tag):
    """Return a supported language for a BCP 47 or POSIX locale, or None."""
    tag = tag.strip().lower().split(".", 1)[0].split("@", 1)[0]
    parts = tag.replace("_", "-").split("-")
    if parts[0] in ("en", "ru"):
        return parts[0]
    if parts[0] == "zh":
        # An explicit writing system takes precedence over the region.
        if "hans" in parts or "chs" in parts:
            return "zh-CN"
        if set(parts) & {"hant", "cht", "tw", "hk", "mo"}:
            return "zh-TW"
        return "zh-CN"
    return None


def _windows_language():
    import ctypes

    language_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    return locale.windows_locale.get(language_id, "")


def _mac_languages():
    # AppleLanguages follows the user's display preferences, which can differ
    # from their region, keyboard or Terminal's character encoding.
    result = subprocess.run(
        ["/usr/bin/defaults", "read", "-g", "AppleLanguages"],
        capture_output=True, text=True, timeout=2, check=True,
    )
    return re.findall(r"[A-Za-z]{2,3}(?:[-_][A-Za-z0-9]+)*", result.stdout)


def detect_language():
    try:
        if sys.platform == "win32":
            tag = _windows_language()
            if tag:
                return normalize_language(tag) or "en"
        elif sys.platform == "darwin":
            for tag in _mac_languages():
                language = normalize_language(tag)
                if language:
                    return language
    except (OSError, AttributeError, UnicodeError, subprocess.SubprocessError):
        pass

    for name in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        value = os.environ.get(name)
        if value:
            for tag in value.split(":"):
                language = normalize_language(tag)
                if language:
                    return language
            if name != "LANGUAGE":
                return "en"
    try:
        return normalize_language(locale.getlocale()[0] or "") or "en"
    except (ValueError, locale.Error):
        return "en"


def set_language(tag="auto"):
    """Apply a session preference without changing the user's system settings."""
    global _language
    language = detect_language() if tag.lower() == "auto" else normalize_language(tag)
    if not language:
        raise ValueError(tag)
    _language = language


def get_language():
    global _language
    if _language is None:
        _language = detect_language()
    return _language


def tr(key, *args):
    """Format only the catalog template, never text supplied by the user."""
    catalog = CATALOGS[get_language()]
    message = catalog.get(key) or CATALOGS["en"][key]
    return message.format(*args) if args else message


def configure_language(args):
    """Consume --lang on either side of --check. Leave file arguments intact."""
    rest = []
    requested = None
    args = iter(args)
    for arg in args:
        if arg == "--lang" or arg.startswith("--lang="):
            if requested is not None:
                raise ValueError("duplicate --lang")
            requested = next(args, "") if arg == "--lang" else arg.partition("=")[2]
        else:
            rest.append(arg)
    if requested is not None:
        set_language(requested)
    else:
        preferred = os.environ.get("AGP_LANG", "")
        set_language(normalize_language(preferred) or "auto")
    return rest
