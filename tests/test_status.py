import unittest
from collections import namedtuple

from report import with_status

Check = namedtuple("Check", "name status")


class StatusTest(unittest.TestCase):
    def test_copy(self):
        old = Check("api", "down")
        self.assertEqual(with_status(old, "up"), Check("api", "up"))
        self.assertEqual(old.status, "down")
