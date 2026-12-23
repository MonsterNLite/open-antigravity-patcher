"""新版构建补丁 gate 的离线回归测试。仅使用临时目录与合成字节。"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "source"
sys.path.insert(0, str(SOURCE))

from patcher.agy import patcher as agy  # noqa: E402
from patcher.manager import patcher as manager  # noqa: E402
from patcher.utils.atomic import apply_patches_to_data  # noqa: E402

PAD = b"\x00" * 16


def _write_temp(data):
    fd, path = tempfile.mkstemp(prefix="ag-gate-")
    os.close(fd)
    with open(path, "wb") as f:
        f.write(data)
    return path


class ManagerGateTests(unittest.TestCase):
    CASES = {
        "x64-2.42": (
            bytes.fromhex("807808007447488b94248800000048895060"),
            bytes.fromhex("c64008019090"),
        ),
        "arm64-2.42": (
            bytes.fromhex("64204039a4010036e49749a9641406a9"),
            bytes.fromhex("84008052"),
        ),
        "arm64-2.43": (
            bytes.fromhex("64204039a4010036e4974aa9641406a9"),
            bytes.fromhex("84008052"),
        ),
    }

    def test_new_manager_gates_roundtrip(self):
        for name, (sig, fix) in self.CASES.items():
            with self.subTest(name=name):
                original = PAD + sig + PAD
                path = _write_temp(original)
                self.addCleanup(os.unlink, path)
                status, gate = manager.get_status(path)
                self.assertEqual(status, "unpatched")
                self.assertIsNotNone(gate)
                kind, offset, matched = manager.MANAGER_GATE.resolve(original)
                self.assertEqual(kind, "unpatched")
                fixed = apply_patches_to_data(bytearray(original), [(offset, matched)])
                self.assertEqual(len(fixed), len(original))
                self.assertEqual(bytes(fixed[offset:offset + len(fix)]), fix)
                with open(path, "wb") as f:
                    f.write(fixed)
                self.assertEqual(manager.get_status(path)[0], "patched")

    def test_old_manager_gate_still_supported(self):
        sig = bytes.fromhex("80780800747e488b54247848895060")
        original = PAD + sig + PAD
        kind, offset, gate = manager.MANAGER_GATE.resolve(original)
        self.assertEqual((kind, offset), ("unpatched", len(PAD)))
        self.assertIn("x64", gate.desc)


class AgyGateTests(unittest.TestCase):
    CASES = {
        "x64-1.6": (
            bytes.fromhex("4885c90f84eb020000807908000f85e1020000"),
            bytes.fromhex("4885c990"),
            9,
        ),
        "x64-1.6-nop": (
            bytes.fromhex("4885c00f84bb010000807808000f1f40000f85ad010000"),
            bytes.fromhex("4885c090"),
            9,
        ),
        "arm64-w3": (
            bytes.fromhex("a00f00b403204039630f0037fabb40f9"),
            bytes.fromhex("23008052"),
            4,
        ),
        "arm64-w10": (
            bytes.fromhex("e00c00b40a204039aa0c00370aac44a9"),
            bytes.fromhex("4a008052"),
            4,
        ),
    }

    def test_new_cli_gates_roundtrip(self):
        for name, (sig, fix, rel) in self.CASES.items():
            with self.subTest(name=name):
                original = (PAD + sig + PAD) * 2
                path = _write_temp(original)
                self.addCleanup(os.unlink, path)
                self.assertEqual(agy.get_status(path)[0], "unpatched")
                patches = []
                for gate_obj, _label in agy.ALL_GATES:
                    for kind, offsets, gate in gate_obj.resolve_all(original):
                        self.assertIn(kind, ("patched", "unpatched"))
                        for offset in offsets:
                            patches.append((offset, gate))
                self.assertTrue(patches)
                fixed = apply_patches_to_data(bytearray(original), patches)
                self.assertEqual(len(fixed), len(original))
                for offset, _gate in patches:
                    self.assertEqual(bytes(fixed[offset:offset + len(fix)]), fix)
                with open(path, "wb") as f:
                    f.write(fixed)
                self.assertEqual(agy.get_status(path)[0], "patched")


if __name__ == "__main__":
    unittest.main()
