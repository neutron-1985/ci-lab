import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from select_services import needed, select

GRAPH = {
    "api": ["shared"],
    "worker": ["shared"],
    "billing": ["services/api"],
    "mail": [],
}


class GraphTest(unittest.TestCase):
    def test_dependents_are_selected(self):
        cases = {
            "сам сервис": (["services/billing/a.py"], ["billing"]),
            "от него зависят": (["services/api/limits.json"], ["api", "billing"]),
            "через один шаг": (["shared/schema.json"], ["api", "billing", "worker"]),
            "ни от кого": (["services/mail/a.py"], ["mail"]),
            "неизвестный путь": (["tools/new.sh"], sorted(GRAPH)),
            "сам граф": (["services/graph.json"], sorted(GRAPH)),
            "похожее имя": (["shared-old/a.json"], sorted(GRAPH)),
        }
        for name, (paths, expected) in cases.items():
            with self.subTest(name):
                self.assertEqual(select(paths, list(GRAPH), GRAPH), expected)

    def test_needed_folders(self):
        self.assertEqual(needed("billing", GRAPH), ["services/api", "services/billing", "shared"])
        self.assertEqual(needed("mail", GRAPH), ["services/mail"])

    def test_every_service_is_declared(self):
        graph = json.loads((ROOT / "services/graph.json").read_text())
        folders = {p.name for p in (ROOT / "services").iterdir() if p.is_dir()}
        self.assertEqual(set(graph), folders)
