#!/usr/bin/env python3
"""Advent of Code 2026, Day 1, Part 2."""

from collections import Counter, defaultdict, deque

from math import isqrt, prod

from pathlib import Path

import sys

def day01_part2(text: str) -> int:
    counts = Counter(map(int, text.split()))
    if len(counts) < 3:
        raise ValueError("expected at least three distinct IDs")
    return prod(sorted(counts, key=counts.__getitem__)[:3])

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day01_part2(path.read_text(encoding="utf-8")))
