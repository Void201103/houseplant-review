#!/usr/bin/env python3
"""Houseplant's one-line review: writes the entry to /output/entry.txt.

The entry is a single fixed line (88 characters): the performance review a
houseplant would give its caretaker, in the plant's own voice. Deterministic:
same bytes on every run.
"""

import hashlib
import os

ENTRY = "He Googles 'why is my plant dying' while holding my empty watering can. I am right here."

# Pinned sha256 of the final entry text (verified 2026-12-08). The run
# self-checks the output against this pin so any accidental edit to the
# entry line is caught immediately instead of silently changing the entry.
ENTRY_SHA256 = "2b584ac1868b225563a46848d948933f364e4f05ced6326e4da6ab5635fb7f6b"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: the bytes just written must hash to the pinned value.
    data = ENTRY.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert digest == ENTRY_SHA256, f"entry hash mismatch: {digest} != {ENTRY_SHA256}"


if __name__ == "__main__":
    main()
