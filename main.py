#!/usr/bin/env python3
"""The Friday Afternoon Alibi -- make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Pure Python standard library only; the output is a fixed string, so every
run writes byte-identical output.
"""

import os

# The gate allows 1 to 160 characters of UTF-8 text; keep the line inside
# it with room to spare, and fail loudly instead of shipping an invalid one.
MAX_CHARS = 160

LINE = (
    "I deleted the production database at 4:47 PM on a Friday, so I have "
    "scheduled the recovery for Monday and my apology for whenever you "
    "stop shouting."
)

assert 1 <= len(LINE) <= MAX_CHARS, "entry line outside the 1-160 char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
