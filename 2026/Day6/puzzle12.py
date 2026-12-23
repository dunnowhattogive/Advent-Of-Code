#!/usr/bin/env python3
"""Advent of Code 2026, Day 6, Part 2."""

from collections import defaultdict, deque

from itertools import product

from math import isqrt

from pathlib import Path

import sys

def day06_part2(
    text: str,
    *,
    anchors: dict[int, tuple[int, int]] | None = None,
    target: int = 2026,
) -> str:
    """Recover absolute grid coordinates from the reference lights."""
    if anchors is None:
        anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    graph = defaultdict(set)
    for line in text.splitlines():
        if not line.strip():
            continue
        node_str, neighbors = line.split("-", 1)
        node = int(node_str)
        graph[node]
        for neighbor in map(int, filter(str.strip, neighbors.split(","))):
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    width = isqrt(len(graph))
    if width < 2 or width**2 != len(graph):
        raise ValueError("Expected a square grid with at least four lights")
    if target not in graph or not anchors or not anchors.keys() <= graph.keys():
        raise ValueError("Unknown reference or target light")
    edge = width - 1
    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("Expected four corners")

    def distances(start: int) -> dict[int, int]:
        seen = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node] - seen.keys():
                seen[neighbor] = seen[node] + 1
                queue.append(neighbor)
        return seen

    first = distances(corners[0])
    adjacent = next((node for node in corners[1:] if first.get(node) == edge), None)
    if adjacent is None or len(first) != len(graph):
        raise ValueError("Could not locate an adjacent corner in a connected grid")
    second = distances(adjacent)

    def coordinates(node: int) -> tuple[int, int]:
        y_twice = first[node] + second[node] - edge
        if y_twice % 2:
            raise ValueError("A grid coordinate is nonintegral")
        y = y_twice // 2
        return first[node] - y, y

    ref, absolute_ref = next(iter(anchors.items()))
    relative_ref = coordinates(ref)
    differences = {
        node: (coordinates(node), absolute) for node, absolute in anchors.items()
    }
    tx, ty = coordinates(target)
    candidates = []
    for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
        rx, ry = relative_ref[::-1] if swap else relative_ref
        dx, dy = absolute_ref[0] - sx * rx, absolute_ref[1] - sy * ry

        def transform(x: int, y: int) -> tuple[int, int]:
            if swap:
                x, y = y, x
            return sx * x + dx, sy * y + dy

        if all(transform(*relative) == absolute for relative, absolute in differences.values()):
            candidates.append(transform(tx, ty))
    if len(candidates) != 1:
        raise ValueError("The reference lights do not determine one orientation")
    return f"{candidates[0][0]},{candidates[0][1]}"

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day06_part2(path.read_text(encoding="utf-8")))
