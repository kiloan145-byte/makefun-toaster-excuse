#!/usr/bin/env python3
"""Two Slices Since March — make.fun entry.

Bounty: The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076

The toaster is the third party in a broken relationship: Ben still
makes two slices since Nora moved out in March, so it burned his
black and told him to eat one, then call her. Writes the one-line
excuse (115 of 160 characters, verified as the grader runs it:
cwd=/, python3 -P -s) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "I burned yours black because you still make two slices since "
    "Nora moved out in March — eat one, then call her, Ben."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: line is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
