import unittest

from report import unique


class UniqueTest(unittest.TestCase):
    def test_order_is_kept(self):
        self.assertEqual(unique(["db", "api", "db"]), ["db", "api"])
