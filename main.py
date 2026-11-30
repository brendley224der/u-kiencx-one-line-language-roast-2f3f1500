#!/usr/bin/env python3
"""One-Line Language Roast — writes a single roast line to /output/entry.txt.

Pure Python standard library only. Deterministic: the same line every run.
"""

import os

ROAST = "TypeScript spent years learning types, then strips them all off at runtime and runs your code naked."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
