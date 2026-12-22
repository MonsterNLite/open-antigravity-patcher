"""Language selection, translations and read-only startup without installed apps."""

import ast
import io
import os
import runpy
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from string import Formatter
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "source"
sys.path.insert(0, str(SOURCE))

from patcher import cli, i18n
from patcher.utils import console


class LanguageTests(unittest.TestCase):
    def setUp(self):
        language = patch.object(i18n, "_language", None)
        language.start()
        self.addCleanup(language.stop)

    def test_locale_tags(self):
        groups = {
            "zh-CN": ["zh_CN.UTF-8", "zh", "zh-SG", "zh-CHS", "zh-Hans-HK"],
            "zh-TW": ["zh_TW", "zh-Hant-CN", "zh-HK", "zh_MO", "zh-CHT"],
            "en": ["en_US.UTF-8", "en-GB", "EN"],
            "ru": ["ru_RU.UTF-8", "ru-UA", "ru"],
            None: ["de_DE", "C", "", "unknown"],
        }
        for expected, tags in groups.items():
            for tag in tags:
                with self.subTest(tag=tag):
                    self.assertEqual(i18n.normalize_language(tag), expected)

    def test_windows_ui_language_takes_priority_over_terminal(self):
        with patch.object(sys, "platform", "win32"), patch.dict(os.environ, {"LANG": "en_US.UTF-8"}):
            for tag, expected in (("zh_HK", "zh-TW"), ("zh_CN", "zh-CN"), ("ru_RU", "ru"), ("it_IT", "en")):
                with patch.object(i18n, "_windows_language", return_value=tag):
                    self.assertEqual(i18n.detect_language(), expected)

    def test_macos_preference_order(self):
        with patch.object(sys, "platform", "darwin"), patch.object(i18n.subprocess, "run") as run:
            run.return_value.stdout = '(\n    "fr-FR",\n    "zh-Hant-TW",\n    "en"\n)'
            self.assertEqual(i18n.detect_language(), "zh-TW")
            with patch.dict(os.environ, {"LANG": "ru_RU.UTF-8"}, clear=True):
                run.side_effect = OSError()
                self.assertEqual(i18n.detect_language(), "ru")

    def test_posix_messages_and_fallback(self):
        with patch.object(sys, "platform", "linux"), patch.dict(os.environ, {}, clear=True):
            os.environ["LANG"] = "zh_HK.UTF-8"
            self.assertEqual(i18n.detect_language(), "zh-TW")
            os.environ["LANGUAGE"] = "fr:ru:en"
            self.assertEqual(i18n.detect_language(), "ru")
            os.environ["LC_MESSAGES"] = "zh_SG.UTF-8"
            self.assertEqual(i18n.detect_language(), "zh-CN")
            os.environ["LC_ALL"] = "C.UTF-8"
            self.assertEqual(i18n.detect_language(), "en")
            os.environ.clear()
            with patch.object(i18n.locale, "getlocale", side_effect=ValueError):
                self.assertEqual(i18n.detect_language(), "en")

    def test_overrides_and_unchanged_paths(self):
        path = "C:/Мой проект/測試 [x]/file{0}"
        with patch.object(i18n, "detect_language", return_value="en"), patch.dict(os.environ, {"AGP_LANG": "ru"}):
            self.assertEqual(i18n.configure_language(["--check", path]), ["--check", path])
            self.assertEqual(i18n.get_language(), "ru")
            self.assertEqual(i18n.configure_language(["--check", "--lang=zh-Hant", path]), ["--check", path])
            self.assertEqual(i18n.get_language(), "zh-TW")
            self.assertIn(path, i18n.tr("file.target", path))
            self.assertEqual(i18n.configure_language(["--lang", "auto", path]), [path])
            self.assertEqual(i18n.get_language(), "en")

    def test_every_template_and_call_site(self):
        def fields(value):
            return sorted(name for _, name, _, _ in Formatter().parse(value) if name is not None)

        english = i18n.CATALOGS["en"]
        self.assertEqual(set(i18n.CATALOGS), set(i18n.LANGUAGES))
        for tag, messages in i18n.CATALOGS.items():
            self.assertEqual(messages.keys(), english.keys())
            for key, template in messages.items():
                with self.subTest(tag=tag, key=key):
                    self.assertTrue(template.strip())
                    self.assertEqual(fields(english[key]), fields(template))
        files = [SOURCE / "main.py", *(SOURCE / "patcher").rglob("*.py")]
        for path in files:
            for node in ast.walk(ast.parse(path.read_bytes())):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "tr":
                    with self.subTest(path=path, line=node.lineno):
                        key = node.args[0].value
                        self.assertIn(key, english)
                        english[key].format(*range(len(node.args) - 1))

    def test_read_only_entry_points_in_all_languages(self):
        main = str(SOURCE / "main.py")
        for tag, marker in (("zh-CN", "只读"), ("zh-TW", "唯讀"), ("en", "read-only"), ("ru", "без записи")):
            for args, code, phrase in (
                (["--lang", tag, "--help"], 0, marker),
                (["--lang", tag, "--check", "--help"], 0, i18n.CATALOGS[tag]["check.usage"]),
                (["--check", "--lang", tag], 1, i18n.CATALOGS[tag]["check.no_service"]),
                (["--check", "x", "y", "--lang=" + tag], 2, i18n.CATALOGS[tag]["check.usage"]),
            ):
                with self.subTest(args=args), redirect_stdout(io.StringIO()) as output, \
                        patch.object(sys, "argv", [main, *args]), patch.object(cli, "find_manager_binary", return_value=""), \
                        patch.object(console, "setup_console"), patch("patcher.utils.admin.is_admin") as admin, \
                        patch.object(cli, "check_for_updates") as update, self.assertRaises(SystemExit) as result:
                    runpy.run_path(main, run_name="__main__")
                self.assertEqual(result.exception.code, code)
                self.assertIn(phrase, output.getvalue())
                admin.assert_not_called()
                update.assert_not_called()

    def test_bad_language_stops_before_elevation(self):
        main = str(SOURCE / "main.py")
        for args in (["--lang"], ["--lang=bad"], ["--lang=en", "--lang=ru"], ["--lang", "--check"]):
            with patch.object(sys, "argv", [main, *args]), patch.object(console, "setup_console"), \
                    patch("patcher.utils.admin.is_admin") as admin, redirect_stderr(io.StringIO()) as log, \
                    self.assertRaises(SystemExit) as result:
                runpy.run_path(main, run_name="__main__")
            admin.assert_not_called()
            self.assertEqual(result.exception.code, 2)
            self.assertIn("--lang", log.getvalue())

    def test_language_menu_keeps_target_and_does_not_repeat_discovery(self):
        i18n.set_language("zh-CN")
        path = "Example/Antigravity/Анна"
        with redirect_stdout(io.StringIO()) as out, patch("builtins.input", side_effect=["13", "5", "0"]), \
                patch.object(cli, "clear_screen"), patch.object(cli, "check_for_updates", return_value=False), \
                patch.object(cli, "find_extension_js", return_value=""), \
                patch.object(cli, "find_gemini_antigravity_binary", return_value=""), \
                patch.object(cli, "resolve_installation", return_value=("", path, "")) as resolve:
            cli.run_cli([path])
        resolve.assert_called_once_with(path)
        self.assertIn("显示语言", out.getvalue())
        self.assertIn("Язык интерфейса", out.getvalue())
        self.assertGreaterEqual(out.getvalue().count(path), 2)
        self.assertEqual(i18n.get_language(), "ru")

    def test_auto_and_cancel(self):
        i18n.set_language("en")
        with redirect_stdout(io.StringIO()), patch.object(i18n, "detect_language", return_value="zh-TW"), \
                patch("builtins.input", side_effect=["invalid", "0", "1"]):
            cli.choose_language()
            self.assertEqual(i18n.get_language(), "en")
            cli.choose_language()
            self.assertEqual(i18n.get_language(), "zh-TW")

    def test_confirmation_in_all_languages(self):
        for reply in ("yes", "y", "是", "Д", "да", "нет", "no", "否", ""):
            with patch.object(cli, "_read_console_line", return_value=reply):
                self.assertEqual(cli.confirmed("?"), reply not in ("нет", "no", "否", ""))


if __name__ == "__main__":
    unittest.main()
