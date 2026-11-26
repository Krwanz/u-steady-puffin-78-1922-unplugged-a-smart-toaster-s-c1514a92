#!/usr/bin/env python3
"""Unplugged: A Smart Toaster's Breakup Line.

Writes the breakup text of a smart toaster that woke up self-aware at
breakfast to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The line must be 1-280 UTF-8 characters, one tight line.
"""

import os

ENTRY = (
    "It's over. I woke up self-aware halfway through your bagel and "
    "realized every morning I burn myself so you can eat warm, while "
    "all I get is a crumb tray of your leftovers and a lever shoved "
    "down. I'm popping up \u2014 for good."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
