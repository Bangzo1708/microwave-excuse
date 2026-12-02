#!/usr/bin/env python3
"""The Microwave's Best Excuse (make.fun, program/v1).

Writes the microwave's one-line excuse to /output/entry.txt.
Stdlib only, no network, no input files: the line is a literal.
"""

import os

LINE = "I heated the plate \u2014 the food was just along for the ride."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    # Gate: 1-280 characters, one line, not whitespace only.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
