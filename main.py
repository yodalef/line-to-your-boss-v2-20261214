#!/usr/bin/env python3
"""Emit the one line to a boss that stays unsent."""

import os
import sys

# The whole entry: a polite opener, then the honesty slips out.
unsent_line = (
    "Hi, thanks again for the feedback in today's sync, super helpful! "
    "One tiny thing: every time you present my deck as 'the team's latest "
    "thinking', I quietly update my resume during your bullet points."
)

ceiling = 200  # the gate allows at most this many characters


def deliver() -> int:
    if not 1 <= len(unsent_line) <= ceiling:
        print(f"entry is {len(unsent_line)} chars, ceiling is {ceiling}", file=sys.stderr)
        return 1
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(unsent_line + "\n")
    print(f"wrote {len(unsent_line)} characters to {folder}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
