#!/usr/bin/env python3
"""make.fun entry #620: "What Your Rice Cooker Has Been Waiting to Say".

Writes exactly one line to /output/entry.txt: the rice cooker's own
voice, after years of watching its person lift the lid mid-steam.

Stdlib only, no network, deterministic: the line is a constant, so the
output file is byte-identical on every run. A gate guard validates the
line is 1–140 characters (the competition gate) before writing and exits
with a clear error if it is not.
"""

import os
import sys

LINE = "You lift my lid every four minutes like the rice is plotting something behind your back."

MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        print(f"error: line is {len(LINE)} characters; gate requires {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
