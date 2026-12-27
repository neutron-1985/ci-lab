import json
import unittest
from pathlib import Path

HERE = Path(__file__).parent


class BillingTest(unittest.TestCase):
    def test_price_covers_limit(self):
        limits = json.loads((HERE / "../api/limits.json").read_text())
        self.assertLessEqual(limits["requests_per_second"], 500)
