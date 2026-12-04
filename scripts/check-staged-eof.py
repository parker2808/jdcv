#!/usr/bin/env python3
"""Check the final newline of staged text without modifying the working tree."""

import subprocess
import sys

SYMLINK_MODE = b"120000"


def git(*args):
    return subprocess.check_output(("git", *args))


def iter_staged_text_paths(raw: bytes):
    """Yield staged paths that are not symlinks from ``git diff --cached --raw -z``."""
    index = 0
    length = len(raw)
    while index < length:
        if raw[index] != ord(":"):
            break
        meta_end = raw.find(b"\0", index)
        if meta_end == -1:
            break
        meta = raw[index + 1 : meta_end].decode("ascii", "surrogateescape")
        parts = meta.split()
        if len(parts) < 5:
            index = meta_end + 1
            continue
        new_mode = parts[1].encode("ascii")
        path_start = meta_end + 1
        path_end = raw.find(b"\0", path_start)
        if path_end == -1:
            break
        path = raw[path_start:path_end]
        index = path_end + 1
        if new_mode == SYMLINK_MODE:
            continue
        yield path


def main():
    raw = git("diff", "--cached", "--raw", "-z", "--diff-filter=ACM")
    missing = []
    for path in iter_staged_text_paths(raw):
        name = path.decode("utf-8", "surrogateescape")
        content = git("show", ":" + name)
        if b"\0" not in content and content and not content.endswith(b"\n"):
            missing.append(name)
    if missing:
        print("Staged files need a final newline: " + ", ".join(missing), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
