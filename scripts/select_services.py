"""Напечатать JSON-список сервисов, которые затронуты между двумя commits."""
import json
import subprocess
import sys


def changed(base, head, cwd="."):
    """Вернуть пути, изменённые между commits."""
    command = ["git", "diff", "--name-only", "--no-renames", "-z", base, head]
    result = subprocess.run(command, cwd=cwd, check=True, capture_output=True, text=True)
    return [p for p in result.stdout.split("\0") if p]


def select(paths, services):
    """Выбрать затронутые сервисы; при сомнении вернуть все."""
    if not paths:
        return sorted(services)
    found = set()
    for path in paths:
        parts = path.split("/")
        if parts[0] == "services" and len(parts) > 2 and parts[1] in services:
            found.add(parts[1])
        elif parts[0] != "services" and path.endswith(".md"):
            continue
        else:
            return sorted(services)
    return sorted(found)


if __name__ == "__main__":
    tree = ["git", "ls-tree", "-d", "--name-only", "HEAD:services"]
    existing = subprocess.run(tree, check=True, capture_output=True, text=True).stdout.split()
    if len(sys.argv) == 3:
        print(json.dumps(select(changed(*sys.argv[1:]), existing)))
    else:
        print(json.dumps(sorted(existing)))
