#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line (1-199 chars) to /output/entry.txt: a Yelp-style review
written by the game character, rating the player who controls them.

The review is assembled from its beats -- rating, the concrete habit
(respawning into the same trap, blaming lag, rage-quitting mid-boss),
the body count, and the closing verdict -- so the line stays a single
crafted sentence with the character's voice throughout.
"""

import os
import sys

# --- Review beats -------------------------------------------------------
RATING = "1 star."

HABIT = (
    "My hero respawns into the same trap for the 47th time, "
    "blames the lag, then rage-quits mid-boss fight."
)

BODY_COUNT = "I died 47 times."

VERDICT = "He learned nothing. Would not respawn again."

LINE = " ".join([RATING, HABIT, BODY_COUNT, VERDICT])

MAX_CHARS = 199


def main() -> int:
    line = LINE.strip()

    # Gate: the entry must be one line of 1-199 chars, UTF-8,
    # not only whitespace.
    if not line:
        print("error: review line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: review line contains a newline", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: review line is {len(line)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("error: review line is only whitespace", file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
