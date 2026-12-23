#!/usr/bin/env python3
"""Advent of Code 2026, Day 5, Part 1."""

import re

from pathlib import Path

import sys

def day05(text: str) -> int:
    def press(value: int, button: str) -> int:
        if button == "oct":
            return int(format(value, "o"))
        if button == "bksp":
            return value // 10
        if button.startswith("*"):
            return value * int(button[1:])
        if button.startswith("/"):
            return value // int(button[1:])
        if "->" in button:
            old, new = button.split("->", 1)
            return int(str(value).replace(old, new))
        return value * 10 ** len(button) + int(button)

    buttons = re.findall(r"\[([^\[\]]+)\]", text)
    reached = frontier = {0}
    for _ in range(3):
        frontier = {press(value, button) for value in frontier for button in buttons} - reached
        reached |= frontier
    return sum(reached)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day05(path.read_text(encoding="utf-8")))
