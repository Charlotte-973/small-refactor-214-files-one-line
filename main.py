#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes the funniest one-line commit message an AI agent could write after
its "small refactor" quietly touched 214 files, to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no external files.
The entry text is a plain string constant below.
"""

import os

ENTRY = "small refactor: moved one function (and 213 of its closest friends)"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
