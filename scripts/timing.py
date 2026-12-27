"""Показать, из чего сложилось время запуска: python3 scripts/timing.py НОМЕР_ЗАПУСКА"""
import json
import subprocess
import sys
from datetime import datetime


def load(run_id):
    """Получить все jobs последней попытки запуска."""
    path = f"repos/{{owner}}/{{repo}}/actions/runs/{run_id}/jobs?per_page=100"
    out = subprocess.run(["gh", "api", "--paginate", "--slurp", path],
                         check=True, capture_output=True, text=True).stdout
    return [job for page in json.loads(out) for job in page["jobs"]]


def spans(jobs):
    """Перевести время в секунды от начала запуска, пропущенные jobs убрать."""
    def seconds(text):
        return datetime.fromisoformat(text).timestamp()

    done = [j for j in jobs if j["conclusion"] != "skipped"]
    zero = min(seconds(j["created_at"]) for j in done)
    return [{"name": j["name"],
             "ready": seconds(j["created_at"]) - zero,
             "start": seconds(j["started_at"]) - zero,
             "end": seconds(j["completed_at"]) - zero} for j in done]


def critical_path(jobs):
    """Пройти от последнего job назад: каждый раз к тому, кого ждали дольше всех."""
    path = [max(jobs, key=lambda j: j["end"])]
    while True:
        before = [j for j in jobs if j["end"] <= path[0]["ready"] + 1 and j not in path]
        if path[0]["ready"] <= 1 or not before:
            return path
        path.insert(0, max(before, key=lambda j: j["end"]))


if __name__ == "__main__":
    jobs = spans(load(sys.argv[1]))
    path = critical_path(jobs)
    print(f"{'job':28}{'готов':>7}{'очередь':>9}{'работа':>8}")
    for j in sorted(jobs, key=lambda j: j["ready"]):
        mark = "*" if j in path else " "
        print(f"{mark} {j['name']:26}{j['ready']:7.0f}{j['start'] - j['ready']:9.0f}{j['end'] - j['start']:8.0f}")
    print(f"весь запуск: {max(j['end'] for j in jobs):.0f} с")
    print(f"работа всех jobs: {sum(j['end'] - j['start'] for j in jobs):.0f} с")
