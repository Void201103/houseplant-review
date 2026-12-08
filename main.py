#!/usr/bin/env python3
"""Houseplant's one-line review: writes the entry to /output/entry.txt.

The entry is a single fixed line (88 characters): the performance review a
houseplant would give its caretaker, in the plant's own voice. Deterministic:
same bytes on every run.
"""

import os

ENTRY = "He Googles 'why is my plant dying' while holding my empty watering can. I am right here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
