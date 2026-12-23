#!/usr/bin/env python3
"""Emit the single funny line this bounty asks for.

The gate accepts UTF-8 text between 1 and 160 characters in
/output/entry.txt. The line confesses a New Year's resolution and
the exact way it collapsed, in one sentence, with nothing around it.
"""

import os

LINE = (
    "I resolved to stop checking my ex's profile, but by 12:04 a.m. "
    "I was three years deep in her cousin's wedding photos, "
    "liking the cake."
)


def validate(line):
    """Refuse to ship anything the sealed gate would reject."""
    if not 1 <= len(line) <= 160:
        raise ValueError("line must fit the 1-160 character gate")
    if not line.strip() or "\n" in line:
        raise ValueError("line must be a single non-blank line")


def main():
    validate(LINE)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(target_dir):
        target_dir = os.getcwd()
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(LINE)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
