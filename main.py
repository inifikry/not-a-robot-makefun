#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence proving the author is human, not an AI.
"""

import os

SENTENCE = (
    "I once argued with my rice cooker for beeping at 3 a.m., "
    "then apologized to it before unplugging it like a guilty roommate."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
