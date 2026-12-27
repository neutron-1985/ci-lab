import json
import unittest
from pathlib import Path

HERE = Path(__file__).parent


class ApiTest(unittest.TestCase):
    def test_limits(self):
        limits = json.loads((HERE / "limits.json").read_text())
        self.assertGreater(limits["requests_per_second"], 0)

    def test_schema(self):
        schema = json.loads((HERE / "../../shared/schema.json").read_text())
        self.assertEqual(schema["version"], 1)
