#!/usr/bin/env python3
"""The Friday Afternoon Alibi -- make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Pure Python standard library only; the output is a fixed string, so every
run writes byte-identical output.
"""

import os

LINE = (
    "I deleted the production database at 4:47 PM on a Friday, so I have "
    "scheduled the recovery for Monday and my apology for whenever you "
    "stop shouting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
