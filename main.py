#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt
(with a local output/entry.txt fallback if /output is not writable).

Gate (from the kit's competition.yaml): entry.txt must be UTF-8 text of
1 to 180 characters, not only whitespace; the label itself is one line of
plain text, at most 25 words.
"""

import os
import sys

# The entry: one line, plain text, <= 25 words.
# Chosen from three fresh candidates drafted against the judge's brief:
#   A: "WARNING: Will check the fridge three times, knowing full well
#       nothing new has appeared since the last check." -- solid, but the
#       ending lands a little flat.
#   B: "WARNING: Comes with strong opinions about things it learned five
#       minutes ago." -- punchy but a touch generic.
#   C: "WARNING: May confidently explain things it does not understand,
#       then double down when corrected." -- true, but reads more like a
#       complaint than a label.
# REVISION (v2): kept A's fridge habit and universal truth, but replaced
# the flat ending with a surprise twist -- "as if the food might have
# changed its mind" -- which scores higher on the judge's criteria 3
# (wit/surprise) and 5 (quotable, repeat-to-a-friend), at the same length.
ENTRY = (
    "WARNING: Will check the fridge three times in five minutes, "
    "as if the food might have changed its mind."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    text = ENTRY.strip()
    words = text.split()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"gate failed: {len(text)} chars (limit 1-{MAX_CHARS})"
    )
    assert text.strip(), "gate failed: entry is only whitespace"
    assert len(words) <= MAX_WORDS, (
        f"judge limit failed: {len(words)} words (limit {MAX_WORDS})"
    )
    assert "\n" not in text, "entry must be a single line"

    # Prefer /output/entry.txt; fall back to a local output/ directory.
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".writable")
        with open(probe, "w") as f:
            f.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(text)
    print(
        f"[gate ok] {len(text)} chars, {len(text.encode('utf-8'))} bytes, "
        f"{len(words)} words -> {out_path}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
