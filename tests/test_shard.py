import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from shard import split

TIMES = {"a": 50, "b": 20, "c": 15, "d": 10, "e": 5}
FILES = [*TIMES, "new"]


class ShardTest(unittest.TestCase):
    def test_every_file_runs_exactly_once(self):
        for count in range(1, 9):
            with self.subTest(count=count):
                parts = split(FILES, TIMES, count)
                self.assertEqual(len(parts), count)
                self.assertEqual(sorted(f for part in parts for f in part), FILES)

    def test_slowest_part_is_not_overloaded(self):
        parts = split(FILES, TIMES, 3)
        self.assertLessEqual(max(sum(TIMES.get(f, 0) for f in part) for part in parts), 50)

    def test_result_does_not_depend_on_input_order(self):
        self.assertEqual(split(FILES, TIMES, 3), split(FILES[::-1], TIMES, 3))
