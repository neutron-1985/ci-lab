import json
import unittest
from pathlib import Path

HERE = Path(__file__).parent


class WorkerTest(unittest.TestCase):
    def test_schema(self):
        schema = json.loads((HERE / "../../shared/schema.json").read_text())
        self.assertEqual(schema["version"], 1)
