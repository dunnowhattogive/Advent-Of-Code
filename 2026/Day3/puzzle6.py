#!/usr/bin/env python3
"""Advent of Code 2026, Day 3, Part 2."""

from pathlib import Path

import sys

def day03_part2(text: str) -> int:
    rows = text.strip().splitlines()
    if not rows:
        return 0
    height, width = len(rows), len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("expected a rectangular grid")
    encoding = str.maketrans(".#", "01")
    masks = [int(row.translate(encoding)[::-1], 2) for row in rows]
    total = 0
    # From a top vertex (x, y), choose the edge (a, b) pointing right and
    # down or horizontal. The orthogonal edge is then (-b, a). Each square
    # has one such top vertex (the left one if tied) and one such edge.
    for span in range(1, min(height, width)):
        for b in range(span):
            a = span - b
            fourth_dx = a - b
            for y in range(height - span):
                fourth = masks[y + span]
                fourth = fourth >> fourth_dx if fourth_dx >= 0 else fourth << -fourth_dx
                starts = masks[y] & (masks[y + b] >> a) & (masks[y + a] << b) & fourth
                total += starts.bit_count()
    return total

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day03_part2(path.read_text(encoding="utf-8")))
