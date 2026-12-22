"""桌面版的离线回归测试。仅使用临时目录和合成的 ASAR。"""

import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "source"
sys.path.insert(0, str(SOURCE))

from patcher import cli, i18n
from patcher.manager import discovery, patcher


def make_asar(version="2.42.0", name="antigravity", **overrides):
    package = json.dumps({"name": name, "version": version}).encode()
    entry = {"offset": "3", "size": len(package), **overrides}
    header = json.dumps({"files": {"package.json": entry}}).encode()
    padding = bytes(-len(header) % 4)
    size = len(header) + len(padding) + 8
    return struct.pack("<IIII", 4, size, size - 4, len(header)) + header + padding + b"abc" + package


class DesktopTests(unittest.TestCase):
    def setUp(self):
        # These assertions exercise the original Chinese messages on any OS.
        for language in (patch.object(i18n, "_language", "zh-CN"),
                         patch.dict(os.environ, {"AGP_LANG": "zh-CN"})):
            language.start()
            self.addCleanup(language.stop)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "测试 [安装] 目录"
        self.app = self.root / "Antigravity"
        self.binary = "language_server.exe" if os.name == "nt" else "language_server"
        self.server = self.install(self.app, "2.42.0")
        self.asar = self.app / "resources" / "app.asar"
        self.launcher = self.app / "Antigravity.exe"
        self.launcher.write_bytes(b"desktop launcher")
        self.backup = Path(str(self.server) + patcher.BAK_EXT)
        self.output = io.StringIO()
        output = contextlib.redirect_stdout(self.output)
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)

    def install(self, directory, version):
        server = directory / "resources" / "bin" / self.binary
        server.parent.mkdir(parents=True)
        server.write_bytes(b"synthetic desktop service")
        (directory / "resources" / "app.asar").write_bytes(make_asar(version))
        return server

    def test_desktop_paths(self):
        for path in (self.app, self.launcher, self.asar, self.asar.parent,
                     self.server.parent, self.server):
            with self.subTest(path=path):
                ide, service, agy = cli.resolve_installation(f'"{path}"')
                self.assertEqual((ide, agy), ("", ""))
                # Default macOS volumes may return Resources for a directory named resources.
                self.assertTrue(self.server.samefile(service), (self.server, service))
        self.assertEqual(discovery.get_antigravity_version(self.server), "2.42.0")

    def test_launcher_requires_its_own_service(self):
        launcher = self.root / "Antigravity.exe"
        launcher.touch()
        self.assertEqual(cli.resolve_installation(str(launcher)), ("", "", ""))

    def test_cli_ide_and_unrelated_files_are_not_manager_targets(self):
        for name, index in (("agy.exe", 2), ("main.js", 0), ("notmain.js", None),
                            ("agy-desktop-helper.exe", None), ("language_server.exe.agybak", None)):
            with self.subTest(name=name):
                path = self.root / name
                path.touch()
                expected = ["", "", ""]
                if index is not None:
                    expected[index] = str(path)
                self.assertEqual(cli.resolve_installation(str(path)), tuple(expected))

    def test_selects_latest_version_despite_mtime_and_unrelated_path_hit(self):
        old = self.install(self.root / "Antigravity Old", "2.9.0")
        os.utime(old, (2_000_000_000, 2_000_000_000))
        other = self.install(self.root / "Other", "99.0")
        (other.parents[1] / "app.asar").write_bytes(make_asar("99.0", name="other"))
        roots = "_win_candidate_roots" if os.name == "nt" else "_posix_candidate_roots"
        with patch.object(discovery, roots, return_value=[str(self.root)]), \
                patch.object(discovery.shutil, "which", return_value=str(other)):
            self.assertEqual(discovery.find_manager_binary(), str(self.server))

    def test_app1_fallback_and_no_unrelated_parent_version(self):
        alt = self.asar.with_name("app1.asar")
        self.asar.rename(alt)
        self.assertEqual(discovery.get_antigravity_version(self.server), "2.42.0")
        alt.rename(self.root / "app.asar")
        self.assertIsNone(discovery.get_antigravity_version(self.server))

    def test_malformed_metadata(self):
        for content in (b"", b"\xff" * 16, make_asar()[:-2], make_asar(offset="-1"),
                        make_asar(size=-1), make_asar(size=2**32), make_asar(version={}),
                        make_asar(version="\x1b[1m"), make_asar(name="other")):
            with self.subTest(content=content[:24]):
                self.asar.write_bytes(content)
                self.assertIsNone(discovery.get_antigravity_version(self.server))

    def test_version_check_does_not_prove_compatibility(self):
        for version, status in (("2.42.0", patcher.VersionStatus.OK),
                                ("2.9.0", patcher.VersionStatus.TOO_OLD),
                                ("bad", patcher.VersionStatus.PARSE_ERROR)):
            with self.subTest(version=version):
                self.asar.write_bytes(make_asar(version))
                self.assertEqual(patcher.check_antigravity_version(self.asar), (status, version))
                self.assertEqual(cli.run_manager_check([str(self.app)]), 2)
        self.assertIn("未识别补丁状态", self.output.getvalue())
        self.assertNotIn("未打补丁", self.output.getvalue())

    def test_explicit_invalid_check_does_not_use_another_install(self):
        with patch.object(cli, "find_manager_binary") as find:
            self.assertEqual(cli.run_manager_check([str(self.root / "missing")]), 1)
            find.assert_not_called()

    def test_check_reports_input_errors_and_unreadable_files(self):
        self.assertEqual(cli.run_manager_check(["--help"]), 0)
        self.assertEqual(cli.run_manager_check(["one", "two"]), 2)
        with patch.object(patcher, "_mapped", side_effect=PermissionError):
            self.assertEqual(cli.run_manager_check([str(self.server)]), 1)
        self.assertIn("无法读取文件", self.output.getvalue())

    def test_check_separates_known_build_and_mismatched_metadata(self):
        digest = hashlib.sha256(self.server.read_bytes()).hexdigest()
        with patch.object(cli, "get_manager_status", return_value=("unpatched", None)), \
                patch.dict(discovery.VERIFIED_BUILDS, {digest: ("2.42.0", "Windows x64")}):
            self.assertEqual(cli.run_manager_check([str(self.launcher)]), 0)
            self.asar.write_bytes(make_asar("2.41.3"))
            self.assertEqual(cli.run_manager_check([str(self.launcher)]), 2)
        self.assertIn("应用版本与服务程序版本不一致", self.output.getvalue())

    def test_menu_reports_unknown_and_keeps_other_installations_separate(self):
        local = self.root / "main.js"
        local.touch()
        with patch.object(sys, "argv", ["main.py"]), \
                patch.object(os, "getcwd", return_value=str(self.root)), \
                patch.object(cli, "find_manager_binary", return_value=str(self.server)), \
                patch.object(cli, "find_agy_binary", return_value=""), \
                patch.object(cli, "find_extension_js", return_value=""), \
                patch.object(cli, "find_gemini_antigravity_binary", return_value=""), \
                patch.object(cli, "check_for_updates"), patch.object(cli, "clear_screen"), \
                patch("builtins.input", return_value="0"):
            cli.run_cli()
        output = self.output.getvalue()
        self.assertIn(str(local), output)
        self.assertIn(str(self.server), output)
        self.assertIn("未识别补丁状态", output)
        self.assertIn("2.42.0", output)

    def test_read_only_entry_point(self):
        main = str(SOURCE / "main.py")
        digest = hashlib.sha256(self.server.read_bytes()).hexdigest()
        with patch.object(sys, "argv", [main, "--check"]), \
                patch("patcher.utils.console.setup_console"), \
                patch("patcher.utils.admin.is_admin") as admin, \
                patch.object(cli, "check_for_updates") as update, \
                patch.object(cli, "find_manager_binary", return_value=str(self.server)), \
                patch.dict(discovery.VERIFIED_BUILDS, {digest: ("2.42.0", "Windows x64")}), \
                self.assertRaises(SystemExit) as result:
            runpy.run_path(main, run_name="__main__")
        self.assertEqual(result.exception.code, 2)
        admin.assert_not_called()
        update.assert_not_called()
        output = self.output.getvalue()
        self.assertIn("Windows x64 2.42.0", output)
        self.assertIn(digest, output)
        self.assertFalse(self.backup.exists())

    def test_unknown_build_preserves_installation_and_backup(self):
        self.backup.write_bytes(b"previous release")
        with patch.object(patcher, "is_locked") as lock, \
                patch.object(patcher, "terminate_processes") as terminate, \
                patch.object(cli, "confirmed", return_value=True) as confirm:
            patcher.do_patch_manager(str(self.server))
            patcher.do_restore_manager(str(self.server))
        for action in (lock, terminate, confirm):
            action.assert_not_called()
        self.assertEqual(self.server.read_bytes(), b"synthetic desktop service")
        self.assertEqual(self.backup.read_bytes(), b"previous release")

    def test_already_modified_file_does_not_replace_backup(self):
        self.backup.write_bytes(b"original")
        with patch.object(patcher, "get_status", return_value=("patched", None)), \
                patch.object(patcher, "_make_backup") as backup:
            patcher.do_patch_manager(str(self.server))
        backup.assert_not_called()
        self.assertEqual(self.backup.read_bytes(), b"original")

    @unittest.skipIf(sys.platform == "darwin", "macOS 重新签名会改变文件内容")
    def test_restore_rejects_other_build_even_if_size_matches(self):
        self.server.write_bytes(b"test-CHANGE-v2")
        gate = patcher.Gate(b"source", b"CHANGE", b"CHANGE")
        with patch.object(patcher, "MANAGER_GATE", gate):
            for suffix in (b"v1", b"older", b"v2"):
                with self.subTest(suffix=suffix):
                    self.backup.write_bytes(b"test-source-" + suffix)
                    problem = patcher._restore_problem(str(self.server), str(self.backup))
                    self.assertEqual(bool(problem), suffix != b"v2")

    def test_can_restore_matching_temporary_backup(self):
        self.server.write_bytes(b"test-CHANGE-v2")
        self.backup.write_bytes(b"test-source-v2")
        gate = patcher.Gate(b"source", b"CHANGE", b"CHANGE")
        with patch.object(patcher, "MANAGER_GATE", gate), \
                patch.object(cli, "confirmed", return_value=True), \
                patch.object(patcher, "resign_macos_binary"), patch.object(patcher, "resign_macos_bundle"), \
                patch.object(patcher, "fix_posix_permissions"):
            patcher.do_restore_manager(str(self.server))
        self.assertEqual(self.server.read_bytes(), b"test-source-v2")
        self.assertEqual(self.backup.read_bytes(), self.server.read_bytes())


if __name__ == "__main__":
    unittest.main()
