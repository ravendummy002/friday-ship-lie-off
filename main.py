#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes a single line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.
"""

import os

LINE = (
    "The rollback is one click, on-call flips to someone else on Monday, "
    "and whatever breaks will break quietly while I'm already at brunch."
)


def main():
    # The gate allows 1 to 140 characters; refuse to write an invalid line.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be <= 140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
