"""История проверок в PostgreSQL. Адрес базы берётся из переменных PG*."""
import json
import subprocess


def query(sql, **values):
    """Выполнить SQL через psql и вернуть вывод."""
    command = ["psql", "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1"]
    for name, value in values.items():
        command += ["-v", f"{name}={value}"]
    return subprocess.run(command, input=sql, check=True, capture_output=True, text=True).stdout


def save(service, status):
    """Записать результат проверки."""
    query("INSERT INTO checks (service, status) VALUES (:'service', :'status');",
          service=service, status=status)


def latest():
    """Вернуть последний статус каждого сервиса."""
    text = query("""
        SELECT coalesce(json_object_agg(service, status), '{}')
        FROM (SELECT DISTINCT ON (service) service, status
              FROM checks ORDER BY service, id DESC) AS last;
    """)
    return json.loads(text)
