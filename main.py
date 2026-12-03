#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one-line entry to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = "4am update: the month's API budget is gone. I told the model to 'just try again' 3,847 times. It listened."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text: str) -> None:
    """Guard: the entry must fit the competition's limits."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(words)}")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
