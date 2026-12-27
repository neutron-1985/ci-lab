"""Выполнить команду /rerun из комментария к PR."""
import json
import os
import re
import subprocess

ALLOWED = {"admin", "maintain", "write"}


def decide(body, role, head):
    """Вернуть None, если команду можно выполнить, иначе причину отказа."""
    if role not in ALLOWED:
        return "нет права записи в репозиторий"
    match = re.fullmatch(r"/rerun ([0-9a-f]{40})", body.strip())
    if not match:
        return "нужен полный SHA: /rerun <40 символов>"
    if match[1] != head:
        return f"в PR уже другой commit: {head}"
    return None


def api(path, *options):
    out = subprocess.run(["gh", "api", path, *options], check=True, capture_output=True, text=True)
    return json.loads(out.stdout or "null")


def failed_run(repo, sha):
    """Найти последний неуспешный запуск CI для commit."""
    pages = api(f"{repo}/actions/workflows/ci.yml/runs?head_sha={sha}&event=pull_request&per_page=100",
                "--paginate", "--slurp")
    runs = [run for page in pages for run in page["workflow_runs"]]
    runs = [run for run in runs if run["status"] == "completed" and run["conclusion"] != "success"]
    return max(runs, key=lambda run: run["id"], default=None)


def main():
    repo = "repos/" + os.environ["GITHUB_REPOSITORY"]
    number, actor = os.environ["PR"], os.environ["ACTOR"]
    role = api(f"{repo}/collaborators/{actor}/permission")["role_name"]
    head = api(f"{repo}/pulls/{number}")["head"]["sha"]
    problem = decide(os.environ["BODY"], role, head)
    if not problem:
        run = failed_run(repo, head)
        if run:
            api(f"{repo}/actions/runs/{run['id']}/rerun-failed-jobs", "--method", "POST")
        else:
            problem = "нет завершённого неуспешного запуска для этого commit"
    text = f"Отказ: {problem}." if problem else f"Повторяю упавшие jobs: {run['html_url']}"
    print(text)
    api(f"{repo}/issues/{number}/comments", "-f", f"body={text}")


if __name__ == "__main__":
    main()
