"""Offline release checks. Never contact GitHub or invoke an installer."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import build
import publish as api


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "packages"
        self.out.mkdir()
        for name in api.PACKAGES:
            (self.out / name).write_bytes(name.encode())
        self.enterContext(patch.object(api, "FOLDER", self.out))

    def test_tag_only_accepts_stable_msi_versions(self):
        for tag in ("main", "v1", "v1.0.2-rc1", "v1.0.0\n", "v01.2.3", "v1.2.65536", "v256.1.0"):
            with self.assertRaises(ValueError):
                api.resolve(tag)

    def test_version_in_staged_application_and_exe(self):
        here = Path.cwd()
        (self.root / "source/patcher").mkdir(parents=True)
        for file in ("source/patcher/constants.py", "source/version.txt"):
            shutil.copyfile(here / file, self.root / file)
        os.chdir(self.root)
        self.addCleanup(os.chdir, here)
        build.stage_version("7.12.343")
        self.assertIn('VERSION = "7.12.343"', Path("source/patcher/constants.py").read_text("utf-8"))
        version = Path("source/version.txt").read_text("utf-8")
        self.assertEqual(version.count("(7, 12, 343, 0)"), 2)
        self.assertEqual(version.count("'7.12.343'"), 2)

    def test_installer_doc_directory_is_not_a_second_executable(self):
        program = self.root / build.CLI
        installed = self.root / "payload/usr/bin"
        installed.mkdir(parents=True)
        (self.root / "payload/usr/share/doc" / build.CLI).mkdir(parents=True)
        program.write_bytes(b"program")
        program.chmod(0o755)
        shutil.copy2(program, installed / build.CLI)
        build.verify_payload(self.root / "payload", program)
        (installed / build.CLI).write_bytes(b"damaged")
        with self.assertRaises(ValueError):
            build.verify_payload(self.root / "payload", program)

    def test_existing_release_and_retry_preserve_bytes(self):
        original = "a" * 64
        files = {api.PACKAGES[0]: original, api.CHECKSUMS: "b" * 64}
        uploads = []

        def upload(command, action, tag, *args):
            self.assertEqual((command, action, tag), ("release", "upload", "v1.4.0"))
            for path in args:
                if path == "--clobber":
                    self.assertEqual(args, (str(self.out / api.CHECKSUMS), "--clobber"))
                    continue
                name = Path(path).name
                uploads.append(name)
                files[name] = api.sha256(Path(path))

        with patch.object(api, "gh", upload), patch.object(api, "release", return_value={"isDraft": False, "url": "test"}), \
                patch.object(api, "assets", side_effect=lambda _: files.copy()):
            api.publish("v1.4.0")
            lines = (self.out / api.CHECKSUMS).read_text().splitlines()
            self.assertEqual(lines[0], f"{original}  {api.PACKAGES[0]}")
            self.assertEqual(len(lines), len(api.PACKAGES))
            (self.out / api.CHECKSUMS).unlink()
            api.publish("v1.4.0")
        self.assertCountEqual(uploads, api.PACKAGES[1:] + [api.CHECKSUMS])

    def test_new_release_publishes_only_after_verification(self):
        hashes = {name: api.sha256(self.out / name) for name in api.PACKAGES}
        draft = {"isDraft": True, "url": "test"}
        published = dict(draft, isDraft=False)

        def digests(_):
            sums = self.out / api.CHECKSUMS
            return {**hashes, api.CHECKSUMS: api.sha256(sums)} if sums.exists() else hashes

        with patch.object(api, "gh") as gh, \
                patch.object(api, "release", side_effect=[None, draft, draft, draft, published]), \
                patch.object(api, "assets", side_effect=digests):
            api.publish("v1.4.1")
        self.assertIn("--draft", gh.call_args_list[0].args)
        self.assertEqual(gh.call_args_list[-1].args, ("release", "edit", "v1.4.1", "--draft=false"))

    def test_incomplete_or_damaged_upload_stays_unpublished(self):
        draft = {"isDraft": True, "assets": []}
        with patch.object(api, "gh") as gh, patch.object(api, "release", return_value=draft):
            with self.assertRaises(RuntimeError):
                api.publish("v1.4.1")
            self.assertEqual(gh.call_count, 1)
            self.assertEqual(gh.call_args.args[1], "upload")

    def test_network_error_does_not_create_release(self):
        error = subprocess.CalledProcessError(1, "gh", stderr="access denied")
        with patch.object(api, "gh", side_effect=error) as gh, self.assertRaises(subprocess.CalledProcessError):
            api.publish("v1.4.1")
        self.assertEqual(gh.call_count, 1)


if __name__ == "__main__":
    unittest.main()
