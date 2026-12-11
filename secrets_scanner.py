#!/usr/bin/env python3
"""A small, dependency-free example of scanning files for common secret formats."""

import argparse
import os
import re
import sys
from pathlib import Path


PATTERNS = (
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    (
        "PEM private key",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ),
)
SKIP_DIRECTORIES = {".git"}


def iter_files(paths):
    for path in paths:
        if not path.exists():
            print(f"error: path does not exist: {path}", file=sys.stderr)
            continue
        if path.is_file():
            yield path
            continue
        if not path.is_dir():
            print(f"error: not a file or directory: {path}", file=sys.stderr)
            continue
        for root, directories, filenames in os.walk(path):
            directories[:] = [name for name in directories if name not in SKIP_DIRECTORIES]
            for filename in filenames:
                yield Path(root, filename)


def scan_file(path):
    try:
        with path.open(encoding="utf-8", errors="replace") as source:
            for line_number, line in enumerate(source, start=1):
                for label, pattern in PATTERNS:
                    if pattern.search(line):
                        yield line_number, label
    except OSError as error:
        print(f"error: cannot read {path}: {error}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        default=[Path(".")],
        help="files or directories to scan (default: current directory)",
    )
    args = parser.parse_args()

    findings = 0
    for path in iter_files(args.paths):
        for line_number, label in scan_file(path):
            print(f"{path}:{line_number}: possible {label}")
            findings += 1

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
