#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "4am update: the month's API budget is gone. "
    "I told the model to 'just try again' 3,847 times. It listened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
