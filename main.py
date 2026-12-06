#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — one-line entry for
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0 (batch 325).

ANCHOR: u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0 — Your
Cat's Name and Why It's Called That: one line of plain text, your cat's name
and why it is called that. Short and honest beats long and invented.

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library only; output is deterministic.
"""

import os

LINE = "Turbo - because he goes zero to sixty across the living room at 3 a.m., hits the wall, and walks away like it was the wall's fault."


def main():
    line = LINE
    assert 1 <= len(line) <= 280, "line must be 1-280 characters"
    assert "\n" not in line, "line must not contain a newline"
    assert " - " in line, "line must give the name, then the reason"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
