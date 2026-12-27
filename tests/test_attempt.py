import os
import unittest


class AttemptTest(unittest.TestCase):
    def test_second_attempt(self):
        self.assertNotEqual(os.environ.get("GITHUB_RUN_ATTEMPT"), "1")
