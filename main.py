#!/usr/bin/env python3
"""make.fun entry: It Works on My Machine: One Line Excuse.

Writes one line -- the excuse that comes right after
"it works on my machine" -- to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

LINE = (
    "It works on my machine \u2014 the one where the cache never expires, "
    "the clock runs on my timezone, and the CEO clicked it twice at 9:03."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
