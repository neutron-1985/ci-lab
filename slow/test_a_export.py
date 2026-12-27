import time
import unittest


class Slow(unittest.TestCase):
    def test_wait(self):
        time.sleep(50)
