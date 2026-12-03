#!/usr/bin/env python3
"""Twice on the Keyboard.

Entry program for the make.fun bounty "One-Star Review, Written by the Cat".

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The review is a fixed, hand-written text — the joke itself is the entry —
and the program's only job is to deliver it exactly, on every run, as valid UTF-8.
Standard library only; no network access, no third-party packages.
"""

import os
import sys

# The review: 18 words, 118 characters, comfortably inside the gate
# (1 to 130 characters of UTF-8 text).
REVIEW = (
    "One star. Warm laptop, stolen lap, endless meetings. "
    "I filed my complaint by strolling across his presentation. Twice."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
