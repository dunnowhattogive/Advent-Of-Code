#!/usr/bin/env python3
"""Advent of Code 2026, Day 6, Part 1."""

from collections import Counter, defaultdict, deque

from math import isqrt, prod

from pathlib import Path

import sys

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

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day06(path.read_text(encoding="utf-8")))
