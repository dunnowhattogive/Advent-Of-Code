import random
import unittest

import solve


class SolverTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(solve.day01("2 3 2 7 5 3 2 5 3 2"), 30)

    def test_least_common_ids(self):
        self.assertEqual(solve.day01_part2("2 2 2 2 3 3 3 5 5 7 11 13"), 1001)

    def test_waypoints(self):
        self.assertEqual(solve.day02("rryb\n"), 16)

    def test_aligned_squares(self):
        rng = random.Random(2026)
        for _ in range(100):
            height, width = rng.randrange(1, 8), rng.randrange(1, 8)
            grid = ["".join(rng.choices(".#", k=width)) for _ in range(height)]
            expected = sum(
                grid[row][col] == grid[row][col + size] ==
                grid[row + size][col] == grid[row + size][col + size] == "#"
                for size in range(1, min(height, width))
                for row in range(height - size)
                for col in range(width - size)
            )
            self.assertEqual(solve.day03("\n".join(grid)), expected)

    def test_barcode_periods(self):
        self.assertEqual(solve.day04("r?rr? b???v gbg?g"), 6)

    def test_reachable_displays(self):
        self.assertEqual(solve.day05("[2] [*2]"), sum({0, 2, 4, 8, 22, 42, 44, 222}))

    def test_grid_center(self):
        grid = ((20, 33, 5), (21, 42, 14), (3, 10, 9))
        lines = [
            f"{grid[r][c]}-" + ",".join(
                str(grid[a][b]) for a, b in ((r + 1, c), (r, c + 1)) if a < 3 and b < 3
            )
            for r in range(3) for c in range(3)
        ]
        self.assertEqual(solve.day06("\n".join(lines)), 42)

    def test_exact_coordinates(self):
        data = ("SHOVEL is between A and C\nC is +1,+3 from B\n"
                "A is at 0,0\nB is between D and E\nD is at 2,2\nE is at 4,-4\n"
                "Z is +0,+0 from MISSING")
        self.assertEqual(solve.day07(data), "2,1")


if __name__ == "__main__":
    unittest.main()
