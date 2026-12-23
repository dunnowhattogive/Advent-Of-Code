#!/usr/bin/env python3
"""Advent of Code 2026, Day 3, Part 1."""

from pathlib import Path

import sys

def day03(text: str) -> int:
    rows = text.strip().splitlines()
    if not rows:
        return 0
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("expected a rectangular grid")
    encoding = str.maketrans(".#", "01")
    masks = [int(row.translate(encoding)[::-1], 2) for row in rows]
    total = 0
    for side in range(1, min(len(rows), width)):
        for top in range(len(rows) - side):
            shared = masks[top] & masks[top + side]
            total += (shared & (shared >> side)).bit_count()
    return total

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day03(path.read_text(encoding="utf-8")))
