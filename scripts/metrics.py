"""Метрики CI за последние запуски: python3 scripts/metrics.py СОБЫТИЕ СКОЛЬКО"""
import json
import math
import subprocess
import sys
from datetime import datetime

PRICE = 0.006  # долларов за минуту Linux x64 с 2 ядрами в закрытом репозитории


def api(path):
    out = subprocess.run(["gh", "api", "repos/{owner}/{repo}/" + path],
                         check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def seconds(start, end):
    return (datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds()


def percentile(values, share):
    """Наименьшее значение, не больше которого доля share всех замеров."""
    return sorted(values)[math.ceil(len(values) * share) - 1]


def summary(runs):
    """runs: список {'conclusion', 'attempt', 'jobs': [{'queue', 'work', 'end'}]}."""
    waits = [max(j["end"] for j in r["jobs"]) for r in runs]
    queues = [j["queue"] for r in runs for j in r["jobs"]]
    minutes = [sum(math.ceil(j["work"] / 60) for j in r["jobs"]) for r in runs]
    return {
        "запусков": len(runs),
        "ожидание p50, с": percentile(waits, 0.5),
        "ожидание p95, с": percentile(waits, 0.95),
        "очередь job p95, с": percentile(queues, 0.95),
        "успешны, %": round(100 * sum(r["conclusion"] == "success" for r in runs) / len(runs)),
        "с повтором, %": round(100 * sum(r["attempt"] > 1 for r in runs) / len(runs)),
        "минут на запуск": round(sum(minutes) / len(runs), 1),
        "цена 1000 запусков, $": round(1000 * PRICE * sum(minutes) / len(runs)),
    }


def load(event, count):
    """Последние завершённые запуски CI; отменённые не считаются."""
    found = api(f"actions/workflows/ci.yml/runs?event={event}&status=completed&per_page=100")
    runs = [r for r in found["workflow_runs"] if r["conclusion"] in ("success", "failure")][:count]
    result = []
    for run in runs:
        jobs = api(f"actions/runs/{run['id']}/jobs?per_page=100")["jobs"]
        jobs = [j for j in jobs if j["conclusion"] != "skipped"]
        if not jobs:
            continue
        first = min(j["created_at"] for j in jobs)
        result.append({
            "conclusion": run["conclusion"], "attempt": run["run_attempt"],
            "jobs": [{"queue": seconds(j["created_at"], j["started_at"]),
                      "work": seconds(j["started_at"], j["completed_at"]),
                      "end": seconds(first, j["completed_at"])} for j in jobs]})
    return result


if __name__ == "__main__":
    for name, value in summary(load(sys.argv[1], int(sys.argv[2]))).items():
        print(f"{name:24}{value:>8g}")
