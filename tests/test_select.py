import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from select_services import changed, select

ALL = ["api", "worker"]


class SelectTest(unittest.TestCase):
    def test_rules(self):
        cases = {
            "один сервис": (["services/api/limits.json"], ["api"]),
            "только документация": (["README.md", "docs/plan.md"], []),
            "документация и сервис": (["README.md", "services/worker/a.py"], ["worker"]),
            "общий файл": (["shared/schema.json"], ALL),
            "workflow": ([".github/workflows/ci.yml"], ALL),
            "неизвестный путь": (["tools/new.sh"], ALL),
            "удалённый сервис": (["services/old/a.py"], ALL),
            "файл рядом с сервисами": (["services/common.json"], ALL),
            "данные внутри сервиса": (["services/api/prompt.md"], ["api"]),
            "пустой список": ([], ALL),
        }
        for name, (paths, expected) in cases.items():
            with self.subTest(name):
                self.assertEqual(select(paths, ALL), expected)

    def test_rename_shows_both_paths(self):
        with tempfile.TemporaryDirectory() as repo:
            def git(*args):
                identity = ["-c", "user.name=t", "-c", "user.email=t@example.invalid"]
                subprocess.run(["git", *identity, *args], cwd=repo, check=True, capture_output=True)

            old, new = Path(repo, "services/api/я.json"), Path(repo, "services/worker/я.json")
            old.parent.mkdir(parents=True)
            new.parent.mkdir(parents=True)
            old.write_text('{"requests_per_second": 100}\n')
            git("init", "-q")
            git("add", ".")
            git("commit", "-qm", "one")
            old.rename(new)
            git("add", "-A")
            git("commit", "-qm", "two")
            self.assertEqual(
                sorted(changed("HEAD^1", "HEAD", cwd=repo)),
                ["services/api/я.json", "services/worker/я.json"],
            )
