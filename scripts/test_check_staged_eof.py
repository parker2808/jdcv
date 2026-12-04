#!/usr/bin/env python3
import importlib.util
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

_MODULE_PATH = Path(__file__).with_name("check-staged-eof.py")
_SPEC = importlib.util.spec_from_file_location("check_staged_eof", _MODULE_PATH)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)
iter_staged_text_paths = _MOD.iter_staged_text_paths
StagedRawParseError = _MOD.StagedRawParseError
SYMLINK_MODE = _MOD.SYMLINK_MODE
_CHECK_SCRIPT = _MODULE_PATH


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

    def test_path_with_spaces(self):
        raw = b":100644 100644 aaaaaaa bbbbbbb M\0" b"docs/my file.md\0"
        paths = list(iter_staged_text_paths(raw))
        self.assertEqual(paths, [b"docs/my file.md"])

    def test_symlink_skipped_regular_missing_newline_still_listed(self):
        raw = (
            b":000000 120000 0000000 2b7a412 A\0"
            b".claude/skills\0"
            b":100644 100644 d56d03e c4ead8a M\0"
            b"no newline.txt\0"
        )
        paths = list(iter_staged_text_paths(raw))
        self.assertEqual(paths, [b"no newline.txt"])

    def test_deleted_entry_not_yielded(self):
        raw = b":100644 0000000 d56d03e 0000000 D\0" b"removed.txt\0"
        paths = list(iter_staged_text_paths(raw))
        self.assertEqual(paths, [])

    def test_missing_colon_prefix_raises(self):
        with self.assertRaises(StagedRawParseError):
            list(iter_staged_text_paths(b"garbage\0"))

    def test_truncated_meta_raises(self):
        with self.assertRaises(StagedRawParseError):
            list(iter_staged_text_paths(b":100644 100644 abc"))

    def test_too_few_meta_fields_raises(self):
        with self.assertRaises(StagedRawParseError):
            list(iter_staged_text_paths(b":100644 100644\0path\0"))

    def test_truncated_path_raises(self):
        with self.assertRaises(StagedRawParseError):
            list(iter_staged_text_paths(b":100644 100644 a b M\0no-nul"))


class EndToEndGitTest(unittest.TestCase):
    def test_staged_eof_check_in_temp_repo(self):
        root = tempfile.mkdtemp(prefix="jdcv-eof-")
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        env = os.environ.copy()
        env["GIT_CONFIG_GLOBAL"] = "/dev/null"
        env["GIT_CONFIG_SYSTEM"] = "/dev/null"

        def git(*args):
            subprocess.run(
                ("git", "-C", root, *args),
                check=True,
                capture_output=True,
                env=env,
            )

        git("init", "-q")
        git("config", "user.email", "test@example.com")
        git("config", "user.name", "Test")
        Path(root, "ok.txt").write_text("line\n", encoding="utf-8")
        Path(root, "bad.txt").write_text("no newline", encoding="utf-8")
        git("add", "ok.txt", "bad.txt")
        proc = subprocess.run(
            ("python3", "-I", str(_CHECK_SCRIPT)),
            cwd=root,
            capture_output=True,
            text=True,
            env={**env, "GIT_DIR": f"{root}/.git", "GIT_WORK_TREE": root},
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("bad.txt", proc.stderr)


if __name__ == "__main__":
    unittest.main()
