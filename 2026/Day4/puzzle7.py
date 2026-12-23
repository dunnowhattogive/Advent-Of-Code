#!/usr/bin/env python3
"""Advent of Code 2026, Day 4, Part 1."""

from pathlib import Path

import sys

def day04(text: str) -> int:
    def period(barcode: str) -> int:
        known = [(i, color) for i, color in enumerate(barcode) if color != "?"]
        for length in range(1, len(barcode)):
            slots = {}
            for i, color in known:
                if slots.setdefault(i % length, color) != color:
                    break
            else:
                return length
        return len(barcode)

    return sum(period(barcode) for barcode in text.split())

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day04(path.read_text(encoding="utf-8")))
