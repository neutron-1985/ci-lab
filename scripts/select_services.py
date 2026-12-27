"""Напечатать JSON-список сервисов, которые затронуты между двумя commits."""
import json
import subprocess
import sys
from pathlib import Path


def changed(base, head, cwd="."):
    """Вернуть пути, изменённые между commits."""
    command = ["git", "diff", "--name-only", "--no-renames", "-z", base, head]
    result = subprocess.run(command, cwd=cwd, check=True, capture_output=True, text=True)
    return [p for p in result.stdout.split("\0") if p]


def needed(service, graph):
    """Вернуть папки, без которых сервис не проверить: свою и всё, от чего он зависит."""
    folders, queue = set(), [f"services/{service}"]
    while queue:
        folder = queue.pop()
        if folder not in folders:
            folders.add(folder)
            queue += graph.get(folder.removeprefix("services/"), [])
    return sorted(folders)


def select(paths, services, graph=None):
    """Выбрать затронутые сервисы; при сомнении вернуть все."""
    if not paths:
        return sorted(services)
    graph = graph or {}
    users = {}
    for service in services:
        for folder in needed(service, graph):
            users.setdefault(folder, set()).add(service)
    found = set()
    for path in paths:
        parts = path.split("/")
        folder = "/".join(parts[:2]) if parts[0] == "services" and len(parts) > 2 else parts[0]
        if folder in users and len(parts) > 1:
            found |= users[folder]
        elif parts[0] != "services" and path.endswith(".md"):
            continue
        else:
            return sorted(services)
    return sorted(found)


if __name__ == "__main__":
    tree = ["git", "ls-tree", "-d", "--name-only", "HEAD:services"]
    existing = subprocess.run(tree, check=True, capture_output=True, text=True).stdout.split()
    graph = json.loads((Path(__file__).parents[1] / "services/graph.json").read_text())
    paths = changed(*sys.argv[1:]) if len(sys.argv) == 3 else []
    print("services=" + json.dumps(select(paths, existing, graph)))
    print("folders=" + json.dumps({s: "\n".join(needed(s, graph)) for s in existing}))
