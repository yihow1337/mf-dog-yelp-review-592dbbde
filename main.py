#!/usr/bin/env python3
"""Write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The review is embedded below so the program never depends on the working
directory; entry.txt in this repo holds the same 195 bytes. Output is fixed,
so every run writes identical bytes.
"""

import os

REVIEW = (
    "Three stars. Brian eats his dinner standing over the sink at midnight so "
    "nothing hits the floor, and the floor is my only income. Two stars are "
    "for the buttered crusts. Brian, I am never asleep."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")
    print(path)


if __name__ == "__main__":
    main()
