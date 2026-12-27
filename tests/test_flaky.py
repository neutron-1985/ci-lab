import random
import unittest

from quarantine import quarantine


class FlakyTest(unittest.TestCase):
    @quarantine(issue="#51", until="2027-01-05")
    def test_sometimes(self):
        self.assertLess(random.random(), 0.0)
