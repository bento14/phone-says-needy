#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single line, in the phone's own voice, to /output/entry.txt,
as required by the make.fun competition
u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.

The joke, in one sentence: the phone spends every night drained to 1%
so its owner can scroll in bed, yet the owner is the one who calls the
phone needy. The "needy" label flips from the phone to the owner.

Draft (first pass): "You only plug me in when I'm at 1% -- even your
plants get watered on a schedule."
Revision (second pass): the plants comparison split the joke into two
ideas and landed soft, so it was cut. The revision keeps one idea --
battery sacrifice for bedtime scrolling -- and ends on the reversal,
"you still call ME needy", which is the surprise and the repeatable
punchline.
"""

import os
import sys

LINE = (
    "I spend every night at 1% so you can scroll in bed \u2014 "
    "and you still call ME needy."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
