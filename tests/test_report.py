import unittest

from report import summary


class SummaryTest(unittest.TestCase):
    def test_names_are_sorted(self):
        self.assertEqual(summary({"db": "down", "api": "up"}), "api=up db=down")

    def test_empty_input_is_an_error(self):
        with self.assertRaises(ValueError):
            summary({})
