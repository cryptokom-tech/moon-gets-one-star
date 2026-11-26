#!/usr/bin/env python3
"""Entry for make.fun bounty 'The Moon Gets One Star'.

Writes one one-star review of the Moon (120 characters or fewer) to
/output/entry.txt. Standard library only, deterministic, no network.

The gate accepts UTF-8 text of 1..120 characters that is not only white
space. This program validates the line before writing it, writes it with
no trailing newline so the file holds exactly the review, then reads the
file back and fails unless the bytes on disk match the line exactly.
"""

import os
import sys

ENTRY = (
    "One star. It moves the ocean twice a day, then acts like the beach "
    "was always wet. My receipts are underwater."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return an error string, or None when the line passes the gate."""
    if not 1 <= len(line) <= 120:
        return "entry is not 1..120 characters"
    if not line.strip():
        return "entry is only white space"
    if "\n" in line or "\r" in line:
        return "entry is not a single line"
    line.encode("utf-8")  # raises if the line is not UTF-8 encodable
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("written file does not match the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
