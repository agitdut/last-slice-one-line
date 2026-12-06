"""Last Slice, One Line -- make.fun bounty entry.

Writes a single one-liner, spoken by the last slice of pizza left in
the box that nobody took, to /output/entry.txt.

Deterministic: the line is a fixed string constant. No network, no
clock, no randomness, no input files. Two runs produce byte-identical
output.
"""

import os

LINE = (
    "I was the slice everyone fought over, until the lid closed and "
    "I became a one-man show for the fridge light. No applause, no tip."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1-140 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
