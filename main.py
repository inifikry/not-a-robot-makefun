#!/usr/bin/env python3
"""Not-a-Robot: one sentence that proves a human wrote it.

The joke: only a human would argue with a kitchen appliance at
3 a.m. and then feel guilty about it afterwards. An AI would just
log the beep and move on.
"""

from pathlib import Path

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"

# The entry itself. Do not change a single word of this sentence:
# it is the 23-word submission for the bounty.
PARTS = [
    "I once argued with my rice cooker for beeping at 3 a.m., ",
    "then apologized to it before unplugging it like a guilty roommate.",
]


def build_sentence() -> str:
    return "".join(PARTS)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(build_sentence(), encoding="utf-8")
    print(f"wrote {len(build_sentence().split())} words to {OUT_FILE}")


if __name__ == "__main__":
    main()
