#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single line, in the phone's own voice, to /output/entry.txt,
as required by the make.fun competition
u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.

First pass (draft): the phone complains it only gets plugged in at 1%,
while even the owner's plants get watered on a schedule.

Second pass (revision): the draft fails criterion 2 -- it carries two
ideas (battery neglect AND plants on a schedule), so after reading it
you cannot say in one sentence what the joke was, and the plants
comparison lands as a mild smile, not a laugh. The revision cuts the
plants entirely and keeps one idea: the phone spends every night
drained to 1% so its owner can scroll in bed, yet the owner is the one
who calls the phone needy. The "needy" label flips from the phone to
the owner -- that reversal is the surprise (criterion 4) and the
repeatable punchline (criterion 5), while battery plus bedtime
scrolling keeps the voice squarely the phone's (criterion 3).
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
