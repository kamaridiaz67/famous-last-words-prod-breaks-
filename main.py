#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one original line — the thing an AI coding agent says in the
instant before it breaks production — to /output/entry.txt.
"""
import os

ENTRY = "Relax, I only changed one line. In twelve files."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
