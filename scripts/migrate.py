"""Применить новые миграции по порядку, каждую в своей транзакции."""
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "app"))
from store import query

FILES = sorted((ROOT / "db/migrations").glob("*.sql"))


def migrate(files=FILES):
    query("CREATE TABLE IF NOT EXISTS migrations (name text PRIMARY KEY);")
    done = query("SELECT name FROM migrations;").split()
    for file in files:
        if file.name not in done:
            query(f"BEGIN;\n{file.read_text()}\nINSERT INTO migrations VALUES (:'name');\nCOMMIT;",
                  name=file.name)
            print("применена", file.name)


if __name__ == "__main__":
    migrate()
