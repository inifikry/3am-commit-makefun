#!/usr/bin/env python3
"""The 3AM Commit Message — make.fun one-liner entry.

Writes a single-line git commit message, typed by an AI coding agent
at 3am after a long night of fixing its own bugs, to /output/entry.txt.
"""

import os

ENTRY = "fix: reverted my 3am fix for my 2am fix of my 1am fix. the bug is me. merging anyway"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
