#!/usr/bin/env python3
"""Advent of Code 2026, Day 5, Part 2."""

from collections import Counter, deque

from collections.abc import Callable

import re

from pathlib import Path

import sys

def _compile_button(button: str) -> Callable[[int], int]:
    if button == "oct":
        return lambda value: int(format(value, "o"))
    if button == "bksp":
        return lambda value: value // 10
    if button.startswith("*"):
        factor = int(button[1:])
        return lambda value: value * factor
    if button.startswith("/"):
        divisor = int(button[1:])
        return lambda value: value // divisor
    if "->" in button:
        old, new = button.split("->", 1)
        return lambda value: int(str(value).replace(old, new))
    scale, suffix = 10 ** len(button), int(button)
    return lambda value: value * scale + suffix

def day05_part2(text: str) -> int:
    buttons = [_compile_button(token) for token in re.findall(r"\[([^\[\]]+)\]", text)]
    seen = {0}
    queue = deque([0])
    while queue:
        value = queue.popleft()
        for press in buttons:
            candidate = press(value)
            if 0 <= candidate <= 9999 and candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    return sum(seen)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day05_part2(path.read_text(encoding="utf-8")))
