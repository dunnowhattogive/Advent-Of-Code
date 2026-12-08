"""Synthetic and independent-reference tests for early Part 2 solvers."""

from itertools import combinations
import random
import unittest

from part2_early import day02_part2, day03_part2, day04_part2, day05_part2


class EarlyPartTwoTests(unittest.TestCase):
    def test_day02_reorders_and_repeats(self):
        self.assertEqual(day02_part2("brb\nor"), 6 + 6 + 4 + 6 + 3)
        self.assertEqual(day02_part2(""), 0)

    def test_day03_diamond_and_axis_aligned_squares(self):
        self.assertEqual(day03_part2(".#.\n#.#\n.#."), 1)
        self.assertEqual(day03_part2("###\n###\n###"), 6)
        self.assertEqual(day03_part2(".....\n.#...\n...#.\n#....\n..#.."), 1)

    def test_day03_against_all_four_point_subsets(self):
        rng = random.Random(23)
        for _ in range(150):
            height, width = rng.randrange(1, 6), rng.randrange(1, 6)
            rows = ["".join(rng.choices(".#", k=width)) for _ in range(height)]
            points = [(x, y) for y, row in enumerate(rows) for x, char in enumerate(row) if char == "#"]
            expected = 0
            for vertices in combinations(points, 4):
                d = sorted((x - a) ** 2 + (y - b) ** 2 for (x, y), (a, b) in combinations(vertices, 2))
                expected += 0 < d[0] == d[1] == d[2] == d[3] and 2 * d[0] == d[4] == d[5]
            self.assertEqual(day03_part2("\n".join(rows)), expected, rows)

    def test_day04_joins_lines_before_solving(self):
        self.assertEqual(day04_part2("r?\ny\nr"), 3)
        self.assertEqual(day04_part2("???\n??"), 1)
        self.assertEqual(day04_part2(""), 0)

    def test_day04_against_residue_model(self):
        rng = random.Random(71)
        for _ in range(300):
            barcode = "".join(rng.choices("roygbv?", k=rng.randrange(1, 41)))
            expected = next(
                period
                for period in range(1, len(barcode) + 1)
                if all(len(set(barcode[i::period]) - {"?"}) < 2 for i in range(period))
            )
            self.assertEqual(day04_part2(barcode), expected, barcode)

    def test_day05_unbounded_presses_bounded_display(self):
        self.assertEqual(day05_part2("[2] [*0]"), 2 + 22 + 222 + 2222)
        self.assertEqual(day05_part2("[9999] [*2]"), 9999)
        self.assertEqual(day05_part2("[0123] [bksp]"), 123 + 12 + 1)
        self.assertEqual(day05_part2("[1000] [oct]"), 1000 + 1750 + 3326 + 6376)
        self.assertEqual(day05_part2("[4->7] [0->8] [/2] [bksp]"), 8 + 4 + 2 + 1 + 7 + 3)


if __name__ == "__main__":
    unittest.main()
