"""Карантин для нестабильного теста: падение видно, но до срока не мешает."""
import functools
from datetime import date, timedelta

LIMIT = timedelta(days=14)


def quarantine(issue, until):
    """Отметить тест. issue: где чинят, until: последний день карантина."""
    last = date.fromisoformat(until)

    def wrap(test):
        @functools.wraps(test)
        def run(self):
            if last > date.today() + LIMIT:
                self.fail(f"карантин дольше {LIMIT.days} дней")
            try:
                test(self)
            except Exception as error:
                if date.today() > last:
                    raise
                self.skipTest(f"карантин до {until}, {issue}: {error!r}")
        return run
    return wrap
