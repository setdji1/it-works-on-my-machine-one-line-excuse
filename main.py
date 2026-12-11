#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single line: the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere else.
"""
import os

LINE = (
    "Because my laptop is the only machine with the 2 a.m. build, "
    "the undocumented env var, and a warm cache \u2014 and the CEO "
    "is watching the demo right now."
)


def validate(line: str) -> str:
    """The gate requires UTF-8 text of 1-200 characters, a single line."""
    if not line or len(line) > 200 or "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line of 1-200 chars")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
