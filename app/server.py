"""Сводка по HTTP: / отдаёт версию и состояние, /health отвечает 200."""
import json
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from report import summary

STATUSES = {"api": "up", "db": "down"}


def reply(path, version):
    """Вернуть код и тело ответа."""
    if path == "/health":
        return 200, {"ok": True}
    if path == "/":
        return 200, {"version": version, "services": len(STATUSES), "summary": summary(STATUSES)}
    return 404, {"error": "нет такого адреса"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = reply(self.path, os.environ["VERSION"])
        data = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    os.environ["VERSION"]
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    ThreadingHTTPServer(("", 8000), Handler).serve_forever()
