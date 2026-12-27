import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from trust import REPO, REPO_ID, trusted

GOOD = {
    "repository": REPO,
    "repository_id": REPO_ID,
    "event_name": "workflow_dispatch",
    "ref": "refs/heads/main",
    "workflow_ref": f"{REPO}/.github/workflows/oidc.yml@refs/heads/main",
}


class TrustTest(unittest.TestCase):
    def test_main_is_trusted(self):
        self.assertTrue(trusted(GOOD))

    def test_everything_else_is_not(self):
        cases = {
            "pull request": {
                "event_name": "pull_request",
                "ref": "refs/pull/1/merge",
                "workflow_ref": f"{REPO}/.github/workflows/oidc.yml@refs/pull/1/merge",
            },
            "другая ветка": {
                "ref": "refs/heads/feature",
                "workflow_ref": f"{REPO}/.github/workflows/oidc.yml@refs/heads/feature",
            },
            "похожая ветка": {"ref": "refs/heads/main-2"},
            "другой workflow": {"workflow_ref": f"{REPO}/.github/workflows/ci.yml@refs/heads/main"},
            "то же имя, другой репозиторий": {"repository_id": "1"},
        }
        for name, change in cases.items():
            with self.subTest(name):
                self.assertFalse(trusted(GOOD | change))

    def test_missing_field_is_not_trusted(self):
        for name in GOOD:
            with self.subTest(name):
                self.assertFalse(trusted({k: v for k, v in GOOD.items() if k != name}))
