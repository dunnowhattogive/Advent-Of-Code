#!/usr/bin/env python3
"""Advent of Code 2026, Day 7, Part 2."""

from fractions import Fraction

from pathlib import Path

import sys

def day07_part2(text: str, *, target: str = "X") -> str:
    """Solve exact linear relations, even when only the target is unique."""
    pivots: dict[str, tuple[dict[str, Fraction], Fraction, Fraction]] = {}

    def add(row: dict[str, Fraction], name: str, amount: Fraction) -> None:
        coefficient = row.get(name, Fraction(0)) + amount
        if coefficient:
            row[name] = coefficient
        else:
            row.pop(name, None)

    half = Fraction(1, 2)
    for line in text.splitlines():
        if not line.strip():
            continue
        lhs, rhs = line.strip().split(" is ", 1)
        row = {lhs: Fraction(1)}
        x = y = Fraction(0)
        if rhs.startswith("at "):
            x, y = map(Fraction, rhs[3:].split(","))
        elif rhs.startswith("between "):
            left, right = rhs[8:].split(" and ")
            add(row, left, -half)
            add(row, right, -half)
        else:
            offset, origin = rhs.split(" from ", 1)
            x, y = map(Fraction, offset.split(","))
            add(row, origin, Fraction(-1))

        while row:
            name = min(row)
            coefficient = row[name]
            previous = pivots.get(name)
            if previous is None:
                pivots[name] = (
                    {key: value / coefficient for key, value in row.items()},
                    x / coefficient,
                    y / coefficient,
                )
                break
            previous_row, px, py = previous
            for key, value in previous_row.items():
                add(row, key, -coefficient * value)
            x -= coefficient * px
            y -= coefficient * py
        else:
            if x or y:
                raise ValueError("Coordinate relations are inconsistent")

    expression = {target: Fraction(1)}
    x = y = Fraction(0)
    for name in sorted(pivots):
        coefficient = expression.pop(name, Fraction(0))
        if not coefficient:
            continue
        row, px, py = pivots[name]
        for key, value in row.items():
            if key != name:
                add(expression, key, -coefficient * value)
        x += coefficient * px
        y += coefficient * py
    if expression:
        raise ValueError(f"{target} does not have uniquely determined coordinates")
    return f"{x},{y}"

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day07_part2(path.read_text(encoding="utf-8")))
