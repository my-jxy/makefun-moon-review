#!/usr/bin/env python3
"""The Moon's review of Earth: one line, written to /output/entry.txt."""

import os

LINE = "I move your oceans for free and you charge rent for a room with a view of me."


def main() -> None:
    # Gate check, same as the scorer's: 1-140 chars, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry out of gate bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
