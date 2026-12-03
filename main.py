#!/usr/bin/env python3
"""The One Percent Excuse.

A laptop's one-line excuse for dying at one percent battery. The program
writes exactly that one line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to a local out/ directory), so a judge can read it as a single short text.

The line is checked against the competition gate before it is written:
UTF-8 text, one line, 1 to 200 characters, not only whitespace. If the
check ever failed, the program would refuse to write anything and exit
non-zero instead of submitting a line the gate would reject.

Stdlib only, no network, no arguments, deterministic: the same line, byte
for byte, on every run.
"""

import os
import sys

LINE = "One percent left, and I'm spending it judging your seventeen open tabs instead of saving them."


def main():
    if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
        print("entry line fails the gate: must be one line of 1-200 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
