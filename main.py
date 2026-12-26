#!/usr/bin/env python3
"""Write one funny excuse for falling asleep in a meeting.

Standard library only, offline, deterministic. Writes a single clean
line of at most 160 characters to /output/entry.txt, falling back to
./entry.txt when /output is not writable.
"""

from pathlib import Path

ENTRY = (
    "I wasn't asleep, I was stress-testing whether this meeting "
    "could survive without me. It could. Rude."
)


def validate(text: str) -> str:
    """Return text unchanged if it passes the entry gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    return text


def main() -> None:
    line = validate(ENTRY)
    payload = line.encode("utf-8")
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(payload)
    except OSError:
        Path("./entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
