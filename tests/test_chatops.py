import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from chatops import decide

HEAD = "a" * 40
OLD = "b" * 40


class DecideTest(unittest.TestCase):
    def test_allowed(self):
        for role in ("write", "maintain", "admin"):
            with self.subTest(role):
                self.assertIsNone(decide(f"/rerun {HEAD}\n", role, HEAD))

    def test_refused(self):
        cases = {
            "посторонний": (f"/rerun {HEAD}", "read"),
            "неизвестная роль": (f"/rerun {HEAD}", "none"),
            "старый commit": (f"/rerun {OLD}", "admin"),
            "без SHA": ("/rerun", "admin"),
            "короткий SHA": ("/rerun aaaaaaa", "admin"),
            "команда внутри текста": (f"не делай /rerun {HEAD}", "admin"),
            "лишняя строка": (f"/rerun {HEAD}\n/deploy", "admin"),
            "похожая команда": (f"/rerunall {HEAD}", "admin"),
        }
        for name, (body, role) in cases.items():
            with self.subTest(name):
                self.assertTrue(decide(body, role, HEAD))
