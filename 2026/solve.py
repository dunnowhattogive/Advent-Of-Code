"""Offline solvers for Advent of Code 2026."""

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import re
import sys

from part2_early import day02_part2, day03_part2, day04_part2, day05_part2
from part2_late import day06_part2, day07_part2, day08_part1, day08_part2


def day01(text: str) -> int:
    top = Counter(map(int, text.split())).most_common(3)
    if len(top) != 3:
        raise ValueError("expected at least three distinct IDs")
    return prod(identifier for identifier, _ in top)


def day01_part2(text: str) -> int:
    counts = Counter(map(int, text.split()))
    if len(counts) < 3:
        raise ValueError("expected at least three distinct IDs")
    return prod(sorted(counts, key=counts.__getitem__)[:3])


def day02(text: str) -> int:
    colors = {color: index for index, color in enumerate("roygbv")}
    current = 0
    distance = 0
    for color in text.strip():
        target = colors[color]
        distance += (target - current) % len(colors) or len(colors)
        current = target
    return distance


def day03(text: str) -> int:
    rows = text.strip().splitlines()
    if not rows:
        return 0
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("expected a rectangular grid")
    encoding = str.maketrans(".#", "01")
    masks = [int(row.translate(encoding)[::-1], 2) for row in rows]
    total = 0
    for side in range(1, min(len(rows), width)):
        for top in range(len(rows) - side):
            shared = masks[top] & masks[top + side]
            total += (shared & (shared >> side)).bit_count()
    return total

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


def day06(text: str) -> int:
    graph = defaultdict(set)
    for line in text.split():
        raw_node, _, neighbors = line.partition("-")
        node = int(raw_node)
        graph[node]
        for neighbor in map(int, filter(None, neighbors.split(","))):
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    side = isqrt(len(graph))
    if side * side != len(graph) or side % 2 == 0:
        raise ValueError("Expected an odd-sided square grid")
    if side == 1:
        return next(iter(graph))

    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("Expected four corners")

    def distances(start: int) -> dict[int, int]:
        seen = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen[neighbor] = seen[node] + 1
                    queue.append(neighbor)
        return seen

    candidates = set(graph)
    for corner in corners:
        candidates.intersection_update(
            node for node, distance in distances(corner).items() if distance == side - 1
        )
    if len(candidates) != 1:
        raise ValueError("Expected a single central light")
    return candidates.pop()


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


from day09 import part1 as day09_part1, part2 as day09_part2
from day10 import day10_part1, day10_part2
from day11 import part1 as day11_part1, part2 as day11_part2
from day12 import part1 as day12_part1

PART_ONE = {1: day01, 2: day02, 3: day03, 4: day04, 5: day05, 6: day06, 7: day07, 8: day08_part1, 9: day09_part1, 10: day10_part1, 11: day11_part1, 12: day12_part1}

PART_TWO = {
    1: day01_part2,
    2: day02_part2,
    3: day03_part2,
    4: day04_part2,
    5: day05_part2,
    6: day06_part2,
    7: day07_part2,
    8: day08_part2,
    9: day09_part2,
    10: day10_part2,
    11: day11_part2,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, choices=sorted(PART_ONE))
    parser.add_argument("input", nargs="?", type=Path, help="path to input; default: standard input")
    parser.add_argument("--part", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    solvers = PART_ONE if args.part == 1 else PART_TWO
    if args.day not in solvers:
        parser.error(f"Day {args.day} Part {args.part} is not implemented")
    text = args.input.read_text(encoding="utf-8") if args.input else sys.stdin.read()
    print(solvers[args.day](text))


if __name__ == "__main__":
    main()
