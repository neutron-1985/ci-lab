"""Напечатать тесты одной части: python3 scripts/shard.py НОМЕР ВСЕГО"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]


def split(files, times, count):
    """Разделить файлы на count частей, близких по времени."""
    unknown = max(times.values(), default=0)
    parts = [[] for _ in range(count)]
    load = [0] * count
    for name in sorted(files, key=lambda f: (-times.get(f, unknown), f)):
        i = load.index(min(load))
        parts[i].append(name)
        load[i] += times.get(name, unknown)
    return parts


if __name__ == "__main__":
    number, count = int(sys.argv[1]), int(sys.argv[2])
    files = sorted(p.stem for p in (ROOT / "slow").glob("test_*.py"))
    times = json.loads((ROOT / "slow/times.json").read_text())
    print(*split(files, times, count)[number - 1])
