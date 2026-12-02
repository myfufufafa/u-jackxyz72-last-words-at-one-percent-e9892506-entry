#!/usr/bin/env python3
"""Last Words at One Percent — entrypoint.

Writes the battery's last words (one line) to /output/entry.txt.
Deterministic: same bytes on every run. Standard library only.
"""

import os

ENTRY_TEXT = "With my last percent, I liked your ex's photo from 2019. It was an accident. It was not an accident."
# Gate: entry must be 1-200 UTF-8 characters, one line, no trailing newline.
assert 1 <= len(ENTRY_TEXT) <= 200 and "\n" not in ENTRY_TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
