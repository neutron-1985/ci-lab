"""Правило доверия: какому токену выдать доступ."""

REPO = "neutron-1985/ci-lab"
REPO_ID = "1513650087"


def trusted(claims):
    """Вернуть True, если токену можно выдать доступ."""
    return claims["repository"] == REPO
