#!/usr/bin/env python3
"""Write the one-line meeting excuse entry to the output file.

Offline and deterministic: the entry text is fixed in this file and the
only side effect is writing it, unchanged, to /output/entry.txt (or to
./entry.txt when /output is not writable).
"""

import os
import sys

ENTRY = "I wasn't asleep, I was stress-testing whether this meeting could survive without me. It could. Rude."


def validate(text):
    """Raise ValueError unless text is a clean single line of 1-160 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain at least one alphanumeric character")
    for ch in text:
        code = ord(ch)
        if code < 32 or 127 <= code <= 159:
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must survive a UTF-8 round-trip")
    return text


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    data = text.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as handle:
            handle.write(data)
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "wb") as handle:
            handle.write(data)
        return "./entry.txt"


def main():
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
