#!/usr/bin/env python3
"""Applying for My Own Job — make.fun entry.

Bounty: Late Again: The One-Line Excuse Contest
https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89

Writes the one-line excuse (107 chars, gate 1-160, verified by
running as the grader: python3 -P -s) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Final rebuild after the winner study: the previous Brenda line was
administrative revenge (hidden keys, deleted snooze) and scored
47.9%. Winners change a human relationship instead. Here Lily is
the second character, the babysitter takes the mother's title at a
specific time (7:04), the mother is the one who loses — replaced
in her own house — and the punchline lands in the final word:
job. She is not punished; she is applying to get her role back.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Sorry I'm late: Lily called the babysitter 'Mom' at 7:04, "
    "so I sat in the driveway applying for my own job."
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
