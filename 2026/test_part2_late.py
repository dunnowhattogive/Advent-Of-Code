import random
import unittest

from part2_late import day06_part2, day07_part2, day08_part1, day08_part2


class LatePartTests(unittest.TestCase):
    def test_day06_recovers_signed_swapped_coordinates(self):
        lights = [83, 11, 72, 28, 64, 39, 51, 42, 96]
        connections = []
        for i, light in enumerate(lights):
            x, y = i % 3, i // 3
            neighbors = [lights[j] for j in (i + 1, i + 3)
                         if (j == i + 1 and x < 2) or (j == i + 3 and y < 2)]
            if neighbors:
                connections.append(f"{light}-{','.join(map(str, neighbors))}")
        anchors = {83: (20, 100), 72: (20, 102), 51: (18, 100)}
        self.assertEqual(day06_part2("\n".join(reversed(connections)),
                                    anchors=anchors, target=39), "19,102")

    def test_day06_rejects_ambiguous_orientation(self):
        with self.assertRaisesRegex(ValueError, "orientation"):
            day06_part2("10-20,30\n20-40\n30-40", anchors={10: (0, 0)}, target=20)

    def test_day07_uses_duplicate_lhs_and_permits_free_points(self):
        equations = [
            "M is between X and A",
            "M is at 6,1",
            "A is at 0,4",
            "U is +1,-2 from V",
        ]
        for count in range(len(equations)):
            with self.subTest(count=count):
                order = equations[count:] + equations[:count]
                self.assertEqual(day07_part2("\n".join(order)), "12,-2")

    def test_day07_rejects_free_target(self):
        with self.assertRaisesRegex(ValueError, "uniquely"):
            day07_part2("X is +4,+2 from U")

    def test_day07_rejects_inconsistency(self):
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            day07_part2("X is at 1,2\nX is at 3,2")

    def test_day08_matches_materialization_across_boundaries(self):
        rng = random.Random(72)
        for seed in ("PQ", "abcde", "uno dos"):
            materialized = seed
            for step in range(1, 70):
                materialized += materialized[step - 1:2 * step - 1][::-1]
            for _ in range(80):
                start = rng.randint(1, len(materialized) - 25)
                text = f"Seed: {seed}\nPassword start: {start}\nPassword length: 25\n"
                self.assertEqual(day08_part1(text),
                                 materialized[start - 1:start + 24])

    def test_day08_large_offset_uses_reversed_source_block(self):
        def query(start, length):
            return f"Seed: XYZ\nPassword start: {start}\nPassword length: {length}\n"

        # Independently identify a block whose end is past the large offset.
        offset = 100_000_000_000_000
        block = 14_142_137
        block_end = 3 + block * (block + 1) // 2
        self.assertGreater(block_end, offset)
        self.assertEqual(day08_part2(query(block_end - offset - 6, 7)),
                         day08_part1(query(block, 7))[::-1])


if __name__ == "__main__":
    unittest.main()
