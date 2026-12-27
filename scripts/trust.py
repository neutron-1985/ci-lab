"""Правило доверия: какому токену выдать доступ."""

REPO = "neutron-1985/ci-lab"
REPO_ID = "1513650087"


def trusted(claims):
    """Вернуть True, если токену можно выдать доступ."""
    expected = {
        "repository_id": REPO_ID,
        "repository": REPO,
        "event_name": "workflow_dispatch",
        "ref": "refs/heads/main",
        "workflow_ref": f"{REPO}/.github/workflows/oidc.yml@refs/heads/main",
    }
    return all(claims.get(name) == value for name, value in expected.items())
