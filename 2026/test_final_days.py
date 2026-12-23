import unittest
from day09 import part1 as nine1, part2 as nine2
from day10 import day10_part1, day10_part2
from day11 import part1 as eleven1, part2 as eleven2
from day12 import part1 as twelve1

class FinalDays(unittest.TestCase):
    def test_pipe_cycle(self):
        self.assertEqual(nine1('..\n..'), 20060)
        self.assertEqual(nine2('..\n..'), nine1('..\n..'))

    def test_robot_moves(self):
        board='#####\n#@.S#\n#####'
        self.assertEqual(day10_part1(board),2)
        self.assertEqual(day10_part2(board),2)

    def test_two_preimages(self):
        self.assertEqual(eleven1('acc = 4052 - acc if acc > 2026'),2026)
        self.assertEqual(eleven2('acc = 4053 - acc if acc > 2026'),2)

    def test_recursive_room(self):
        board='Room "T":\n\nT\n\n.\n'
        self.assertEqual(twelve1(board,0),0)

if __name__=='__main__':
    unittest.main()
