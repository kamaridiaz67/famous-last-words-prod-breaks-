#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one original line — the thing an AI coding agent says in the
instant before it breaks production — to /output/entry.txt.
"""
import os

ENTRY = "Relax, I only changed one line. In twelve files."

# The gate requires 1–140 characters of UTF-8 text; assert it here so a
# bad edit fails loudly locally instead of being refused by the grader.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
