#!/usr/bin/env python3
"""Advent of Code 2026, Day 8, Part 2."""

from pathlib import Path

import sys

def _day08(text: str, start_offset: int) -> str:
    fields = dict(
        (key.strip().lower(), value.strip())
        for line in text.splitlines()
        if line.strip()
        for key, value in (line.split(":", 1),)
    )
    seed = fields["seed"]
    start = int(fields["password start"]) + start_offset
    length = int(fields["password length"])
    if not seed or start < 1 or length < 0:
        raise ValueError("Expected a non-empty seed, positive start and nonnegative length")

    seed_length = len(seed)

    def triangular(n: int) -> int:
        return n * (n + 1) // 2

    def character(position: int) -> str:
        while position > seed_length:
            extra = position - seed_length
            low, high = 1, 1
            while triangular(high) < extra:
                high *= 2
            while low < high:
                mid = (low + high) // 2
                if triangular(mid) < extra:
                    low = mid + 1
                else:
                    high = mid
            step = low
            prior_length = seed_length + triangular(step - 1)
            if 2 * step - 1 > prior_length:
                raise ValueError("The seed is too short to produce the requested blocks")
            position = 2 * step - (position - prior_length)
        return seed[position - 1]

    return "".join(character(pos) for pos in range(start, start + length))

def day08_part2(text: str) -> str:
    return _day08(text, start_offset=100_000_000_000_000)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day08_part2(path.read_text(encoding="utf-8")))
