#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — Variant C (chores / Sunday evening).

Writes a single-line product review of being an adult to /output/entry.txt,
then (guarded) copies it to the repo root so a read-only repo never crashes.
"""

import os
import shutil

ENTRY = (
    "One star: spent Sunday night folding a mountain of laundry I wore once, "
    "while Monday quietly loaded in the background, unpaid and unskippable."
)


def main():
    # Gate check: sealed scorer requires 1-160 chars, <=25 words, one line.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
