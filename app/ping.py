"""Проверка доступности узла."""
import subprocess


def ping(host):
    return subprocess.run(["ping", "-c1", "--", host], check=True)
