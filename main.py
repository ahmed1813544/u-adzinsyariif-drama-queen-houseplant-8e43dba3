#!/usr/bin/env python3
"""Drama Queen Houseplant - one dramatic line from an unwatered houseplant.

Writes exactly one line of UTF-8 text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output). Deterministic: every run
produces byte-identical output. Python standard library only.
"""

import os

LINE = "Day fourteen without water: I have started shedding leaves as a cry for help, and you just called it 'autumn decor'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
