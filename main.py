#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a week
without water to /output/entry.txt (or ./output/entry.txt when run locally).

The line: day 7, a measurable count; the plant writes its will in the dust
on its own leaves (second beat, irreversible); the cactus inherits
everything. Dry, deadpan, no photosynthesis/drama-queen/"water me" cliche.
Strongest word ("everything") sits last, per the judge's brief.
"""

import os
import sys

ENTRY = "Day 7 without water. I've written my will in the dust on my own leaves. The cactus gets everything."


def main() -> int:
    text = ENTRY.strip()
    # Gate: 1-140 chars, <= 20 words, exactly one line, not only whitespace.
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range"
    assert len(text.split()) <= 20, f"word count {len(text.split())} over 20"
    assert "\n" not in text and text.strip(), "must be a single non-blank line"

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {len(text.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
