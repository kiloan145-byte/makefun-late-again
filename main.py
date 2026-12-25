#!/usr/bin/env python3
"""Payback: Brenda Deleted Snooze Forever — make.fun entry.

Bounty: Late Again: The One-Line Excuse Contest
https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89

Writes the one-line excuse (159 chars, gate 1-160) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The rebuild gives the alarm a name and a grudge: Brenda is the second
character, the boss is the witness, snooze is deleted forever so the
speaker loses permanently, the numbers (6:30, 9 snoozes, 4:00) drive
the irreversible retaliation, and the threat lands in the final word:
payback.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Sorry I'm late: I snoozed Brenda, my 6:30 alarm, 9 times; she hid "
    "my keys, texted my boss 'still dreaming,' set tomorrow 4:00, "
    "deleted snooze forever: payback."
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
