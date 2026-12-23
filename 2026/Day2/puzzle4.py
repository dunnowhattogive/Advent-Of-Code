#!/usr/bin/env python3
"""Advent of Code 2026, Day 2, Part 2."""

from collections import Counter, deque

from pathlib import Path

import sys

def day02_part2(text: str) -> int:
    colors = "roygbv"
    indices = {color: index for index, color in enumerate(colors)}
    remaining = Counter(indices[color] for color in "".join(text.split()))
    current = 0
    distance = 0
    while remaining:
        target = max(remaining, key=lambda color: (color - current) % 6 or 6)
        repeats = remaining.pop(target)
        # Once this color is reached, repeating it always wins the next choice.
        distance += ((target - current) % 6 or 6) + 6 * (repeats - 1)
        current = target
    return distance

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day02_part2(path.read_text(encoding="utf-8")))
