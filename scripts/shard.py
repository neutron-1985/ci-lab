"""Напечатать тесты одной части: python3 scripts/shard.py НОМЕР ВСЕГО"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]


def split(files, times, count):
    """Разделить файлы на count частей."""
    size = -(-len(files) // count)
    return [files[i * size:(i + 1) * size] for i in range(count)]


if __name__ == "__main__":
    number, count = int(sys.argv[1]), int(sys.argv[2])
    files = sorted(p.stem for p in (ROOT / "slow").glob("test_*.py"))
    times = json.loads((ROOT / "slow/times.json").read_text())
    print(*split(files, times, count)[number - 1])
