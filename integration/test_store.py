import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path[:0] = [str(ROOT / "app"), str(ROOT / "scripts")]
from migrate import FILES, migrate
from store import latest, query, save


class StoreTest(unittest.TestCase):
    def setUp(self):
        query("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")

    def test_last_status_wins(self):
        migrate()
        save("api", "down")
        save("api", "up")
        save("db", "it's down")
        self.assertEqual(latest(), {"api": "up", "db": "it's down"})

    def test_no_checks_yet(self):
        migrate()
        self.assertEqual(latest(), {})

    def test_upgrade_keeps_data(self):
        for count in range(1, len(FILES)):
            with self.subTest(FILES[count].name):
                self.setUp()
                migrate(FILES[:count])
                save("api", "up")
                migrate()
                self.assertEqual(latest(), {"api": "up"})
