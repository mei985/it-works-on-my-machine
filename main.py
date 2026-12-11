#!/usr/bin/env python3
"""One-line excuse for the make.fun bounty
"It Works on My Machine: One Line Excuse" — the excuse that follows
"it works on my machine" when it works nowhere else."""

import os

LINE = (
    "It works on my machine — the one env var that mattered only "
    "existed in my shell history, and the CFO double-clicked Pay "
    "twice at 3:07 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
