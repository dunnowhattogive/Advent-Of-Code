"""Offline Part 2 solutions for Days 2 through 5."""

from collections import Counter, deque
from collections.abc import Callable
import re


def day02_part2(text: str) -> int:
    colors = "roygbv"
    indices = {color: index for index, color in enumerate(colors)}
    remaining = Counter(indices[color] for color in "".join(text.split()))
    current = 0
    distance = 0
    while remaining:
        target = max(remaining, key=lambda color: (color - current) % 6 or 6)
        repeats = remaining.pop(target)
        # Once this color is reached, repeating it always wins the next choice.
        distance += ((target - current) % 6 or 6) + 6 * (repeats - 1)
        current = target
    return distance


def day03_part2(text: str) -> int:
    rows = text.strip().splitlines()
    if not rows:
        return 0
    height, width = len(rows), len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("expected a rectangular grid")
    encoding = str.maketrans(".#", "01")
    masks = [int(row.translate(encoding)[::-1], 2) for row in rows]
    total = 0
    # From a top vertex (x, y), choose the edge (a, b) pointing right and
    # down or horizontal. The orthogonal edge is then (-b, a). Each square
    # has one such top vertex (the left one if tied) and one such edge.
    for span in range(1, min(height, width)):
        for b in range(span):
            a = span - b
            fourth_dx = a - b
            for y in range(height - span):
                fourth = masks[y + span]
                fourth = fourth >> fourth_dx if fourth_dx >= 0 else fourth << -fourth_dx
                starts = masks[y] & (masks[y + b] >> a) & (masks[y + a] << b) & fourth
                total += starts.bit_count()
    return total


def day04_part2(text: str) -> int:
    barcode = "".join(text.split())
    n = len(barcode)
    if n < 2:
        return n

    by_color: dict[str, bytearray] = {}
    for i, char in enumerate(barcode):
        if char != "?":
            if char not in by_color:
                by_color[char] = bytearray((n + 7) // 8)
            by_color[char][i // 8] |= 1 << (i % 8)
    if len(by_color) < 2:
        return 1
    masks = [int.from_bytes(bits, "little") for bits in by_color.values()]
    known = sum(masks)  # Distinct colors occupy disjoint bits.
    pairs = [(mask, known ^ mask) for mask in masks]
    # Two distinct known colors cannot occupy the same position in a repeat.
    # A conflict at distance d rules out exactly the divisors of d.
    conflicts = bytearray(n)
    for gap in range(1, n):
        conflicts[gap] = any(mask & (other >> gap) for mask, other in pairs)
    for length in range(2, n):
        if not any(conflicts[length::length]):
            return length
    return n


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
