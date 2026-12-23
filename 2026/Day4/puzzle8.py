#!/usr/bin/env python3
"""Advent of Code 2026, Day 4, Part 2."""

from pathlib import Path

import sys

def day04_part2(text: str) -> int:
    barcode = "".join(text.split())
    n = len(barcode)
    if n < 2:
        return n

    by_color: dict[str, bytearray] = {}
    for i, char in enumerate(barcode):
        if char != "?":
            if char not in by_color:
                by_color[char] = bytearray((n + 7) // 8)
            by_color[char][i // 8] |= 1 << (i % 8)
    if len(by_color) < 2:
        return 1
    masks = [int.from_bytes(bits, "little") for bits in by_color.values()]
    known = sum(masks)  # Distinct colors occupy disjoint bits.
    pairs = [(mask, known ^ mask) for mask in masks]
    # Two distinct known colors cannot occupy the same position in a repeat.
    # A conflict at distance d rules out exactly the divisors of d.
    conflicts = bytearray(n)
    for gap in range(1, n):
        conflicts[gap] = any(mask & (other >> gap) for mask, other in pairs)
    for length in range(2, n):
        if not any(conflicts[length::length]):
            return length
    return n

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day04_part2(path.read_text(encoding="utf-8")))
