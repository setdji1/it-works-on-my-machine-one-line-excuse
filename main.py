#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single line: the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere else.
"""
import os

LINE = (
    "Because my laptop still has the 2 a.m. build, the undocumented env var, "
    "and a warm cache \u2014 and the CEO is watching the demo right now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
