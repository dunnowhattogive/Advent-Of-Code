"""Offline helpers for the later 2026 puzzles."""

from collections import defaultdict, deque
from fractions import Fraction
from itertools import product
from math import isqrt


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


def day08_part1(text: str) -> str:
    return _day08(text, start_offset=0)


def day08_part2(text: str) -> str:
    return _day08(text, start_offset=100_000_000_000_000)
