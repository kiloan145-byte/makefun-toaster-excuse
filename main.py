#!/usr/bin/env python3
"""EvictedToast — make.fun entry.

Bounty: The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076

The toaster retaliates against the landlord: counted inspections, a
hiding place in the hot oven, a neglected crumb tray, a permanently
branded toast, and a closing demand. Writes the one-line excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Your landlord called me a 'fire hazard' at 14 inspections, "
    "you hid me in the hot oven, never cleaned my tray — so I "
    "branded his toast 'EVICTED': 'Pay rent.'"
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
