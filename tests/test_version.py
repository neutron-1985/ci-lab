import sys
import unittest


class VersionTest(unittest.TestCase):
    def test_supported(self):
        self.assertLess(sys.version_info[:2], (3, 14))
