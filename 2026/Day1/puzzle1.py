#!/usr/bin/env python3
"""Advent of Code 2026, Day 1, Part 1."""

from collections import Counter, defaultdict, deque

from math import isqrt, prod

from pathlib import Path

import sys

def day01(text: str) -> int:
    top = Counter(map(int, text.split())).most_common(3)
    if len(top) != 3:
        raise ValueError("expected at least three distinct IDs")
    return prod(identifier for identifier, _ in top)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day01(path.read_text(encoding="utf-8")))
