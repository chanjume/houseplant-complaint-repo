#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single line a houseplant sends its owner after a week without
water to /output/entry.txt (or ./output/entry.txt when run locally).

The line: day 7, a measurable count; the plant writes its will in the dust
on its own leaves (second beat, irreversible); the cactus inherits
everything. Dry, deadpan, no photosynthesis / drama-queen / "water me"
cliche. The strongest word ("everything") sits last, per the judge's brief.
"""

import os
import sys

ENTRY = (
    "Day 7 without water. I've written my will in the dust "
    "on my own leaves. The cactus gets everything."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> None:
    """Gate: 1-140 chars, <= 20 words, exactly one line, not blank."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} out of 1-{MAX_CHARS} range")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"word count {len(words)} over {MAX_WORDS}")
    if "\n" in text or not text.strip():
        raise ValueError("must be a single non-blank line")


def output_path() -> str:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = ENTRY.strip()
    validate(text)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify what landed on disk matches the gated entry exactly.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match ENTRY"
    print(f"wrote {len(text)} chars, {len(text.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
