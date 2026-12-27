"""Напечатать JSON-список сервисов, которые затронуты между двумя commits."""
import json
import subprocess
import sys


def changed(base, head, cwd="."):
    """Вернуть пути, изменённые между commits."""
    command = ["git", "diff", "--name-only", base, head]
    result = subprocess.run(command, cwd=cwd, check=True, capture_output=True, text=True)
    return result.stdout.splitlines()


def select(paths, services):
    """Выбрать затронутые сервисы из списка существующих."""
    return sorted(name for name in services if any(p.startswith(f"services/{name}/") for p in paths))


if __name__ == "__main__":
    tree = ["git", "ls-tree", "-d", "--name-only", "HEAD:services"]
    existing = subprocess.run(tree, check=True, capture_output=True, text=True).stdout.split()
    if len(sys.argv) == 3:
        print(json.dumps(select(changed(*sys.argv[1:]), existing)))
    else:
        print(json.dumps(sorted(existing)))
