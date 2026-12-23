#!/usr/bin/env python3
"""Advent of Code 2026, Day 2, Part 1."""

from pathlib import Path

import sys

def day02(text: str) -> int:
    colors = {color: index for index, color in enumerate("roygbv")}
    current = 0
    distance = 0
    for color in text.strip():
        target = colors[color]
        distance += (target - current) % len(colors) or len(colors)
        current = target
    return distance

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day02(path.read_text(encoding="utf-8")))
