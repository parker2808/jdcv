#!/usr/bin/env python3
import importlib.util
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("check-staged-eof.py")
_SPEC = importlib.util.spec_from_file_location("check_staged_eof", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)
iter_staged_text_paths = _MOD.iter_staged_text_paths
SYMLINK_MODE = _MOD.SYMLINK_MODE


class StagedTextPathsTest(unittest.TestCase):
    def test_skips_symlink_and_keeps_regular_files(self):
        raw = (
            b":000000 120000 0000000 2b7a412 A\0"
            b".claude/skills\0"
            b":100644 100644 d56d03e c4ead8a M\0"
            b"AGENTS.md\0"
        )
        paths = list(iter_staged_text_paths(raw))
        self.assertEqual(paths, [b"AGENTS.md"])

    def test_symlink_mode_constant(self):
        self.assertEqual(SYMLINK_MODE, b"120000")


if __name__ == "__main__":
    unittest.main()
