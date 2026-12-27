#!/usr/bin/env python3
"""The Funniest Out-of-Office Reply for New Year's Day.

Writes one single-sentence out-of-office reply to /output/entry.txt
as UTF-8 text, 1-280 characters, one line.
"""

import os

LINE = (
    "Out of office for New Year's Day: I am currently in a committed "
    "relationship with my couch, and my inbox has agreed to see other "
    "people until January 2nd."
)


def validate(text):
    """Validate the out-of-office line: a single-line string of 1-280 chars."""
    if not isinstance(text, str):
        raise ValueError(f"line must be text, got {type(text).__name__}")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line length must be 1-280, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text != text.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line must not contain control characters")
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    content = raw.decode("utf-8")
    if content != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    validate(content.rstrip("\n"))
    print(LINE)


if __name__ == "__main__":
    main()
