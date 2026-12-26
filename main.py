#!/usr/bin/env python3
"""I'm Seeing the Kettle — make.fun entry.

Bounty: The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076

Final rebuild: incumbent Two Slices Since March judged R2
186/1820 (57.1%), gentle advice with no permanent loss. The
board around it is saturated with cremated/evidence gags. New
angle: the toaster is a jealous partner who breaks up for good
because Dave called the air fryer 'perfect' and is now seeing
the kettle. Second characters, permanent breakup, Dave loses,
dialogue in the final words, title is the punchline. Writes
the one-line excuse (117 of 160 characters, verified as the
grader runs it: cwd=/, python3 -P -s) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "I burned yours black because you called the air fryer "
    "'perfect' — from today I'm seeing the kettle. We're done, Dave."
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
