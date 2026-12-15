#!/usr/bin/env python3
"""One-line entry: the funniest reason for running late today.

Prints exactly one line and, when the grading sandbox provides
/output, also writes that same line to /output/entry.txt.
"""

import os

# Tightened after a first read: dropping "this morning" gets to the
# standoff faster, and the em dash gives the excuse its deadpan pause.
LINE = (
    "Sorry I'm late \u2014 my Roomba cornered me in the kitchen and circled "
    "slowly, like today was finally the day it chose violence."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
