#!/usr/bin/env python3
"""One-star review of Planet Earth (make.fun bounty entry).

Holds the entry line as a constant, validates it (UTF-8, 1-159
characters, a single line, not only whitespace), writes it to
/output/entry.txt with no trailing newline, then verifies the write by
reading the file back through a separate function.

Standard library only. Run with: python3 main.py
"""

import os
import sys
import unicodedata

ENTRY = "One star: Earth's alarm clock is a mosquito, and it only goes off at 3 a.m., right after you finally fall asleep."

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 159


def validate(text):
    """Return an error message string, or None if the text is valid."""
    if not isinstance(text, str):
        return "entry is not text"
    if not text.strip():
        return "entry is empty or only whitespace"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if any(unicodedata.category(ch) == "Cc" for ch in text):
        return "entry contains a control character"
    if not MIN_LEN <= len(text) <= MAX_LEN:
        return "entry must be %d-%d characters, got %d" % (
            MIN_LEN,
            MAX_LEN,
            len(text),
        )
    try:
        text.encode("utf-8")
    except (UnicodeEncodeError, ValueError):
        return "entry is not valid UTF-8 text"
    return None


def verify_written(path, expected):
    """Read the file back and check it matches the expected text exactly."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        actual = handle.read()
    if actual != expected:
        return "read-back mismatch: file holds %r, expected %r" % (
            actual,
            expected,
        )
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("validation failed: %s" % error, file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    error = verify_written(OUTPUT_PATH, ENTRY)
    if error is not None:
        print("verification failed: %s" % error, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
