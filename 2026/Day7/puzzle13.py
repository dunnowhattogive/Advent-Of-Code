#!/usr/bin/env python3
"""Advent of Code 2026, Day 7, Part 1."""

from collections import Counter, defaultdict, deque

from fractions import Fraction

from pathlib import Path

import sys

def day07(text: str) -> str:

    points = {}
    rules = {}
    followers = defaultdict(set)
    remaining = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        name, instruction = line.strip().split(" is ", 1)
        if instruction.startswith("at "):
            x, y = map(Fraction, instruction[3:].split(","))
            points[name] = x, y
            continue
        if instruction.startswith("between "):
            left, right = instruction[8:].split(" and ")
            deps = left, right
            offset = None
        else:
            coords, origin = instruction.split(" from ")
            deps = (origin,)
            x, y = map(Fraction, coords.split(","))
            offset = x, y
        rules[name] = deps, offset
        remaining[name] = set(deps)
        for dep in deps:
            followers[dep].add(name)

    ready = deque(points)
    while "SHOVEL" not in points and ready:
        resolved = ready.popleft()
        for name in followers[resolved]:
            missing = remaining[name]
            missing.remove(resolved)
            if missing:
                continue
            deps, offset = rules[name]
            x, y = points[deps[0]]
            if offset is None:
                a, b = points[deps[1]]
                points[name] = (x + a) / 2, (y + b) / 2
            else:
                dx, dy = offset
                points[name] = x + dx, y + dy
            ready.append(name)

    if "SHOVEL" not in points:
        raise ValueError("SHOVEL cannot be resolved from known coordinates")
    x, y = points["SHOVEL"]
    return f"{x},{y}"

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day07(path.read_text(encoding="utf-8")))
