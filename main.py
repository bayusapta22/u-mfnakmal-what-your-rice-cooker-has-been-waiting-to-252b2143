#!/usr/bin/env python3
"""make.fun entry #620: "What Your Rice Cooker Has Been Waiting to Say".

Writes exactly one line to /output/entry.txt: the rice cooker's own
voice, after years of watching its person lift the lid mid-steam.

Stdlib only, no network, deterministic: the line is a constant, so the
output file is byte-identical on every run.
"""

import os

LINE = "You lift my lid every four minutes like the rice is plotting something behind your back."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
