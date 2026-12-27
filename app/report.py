"""Сводка состояния сервисов."""


def summary(statuses):
    """Вернуть строку вида 'api=up db=down', имена по алфавиту."""
    if not statuses:
        raise ValueError("нет данных о сервисах")
    return " ".join(f"{name}={statuses[name]}" for name in sorted(statuses))


def unique(names):
    """Вернуть имена без повторов в порядке первого появления."""
    return list(dict.fromkeys(names))


def with_status(check, status):
    """Вернуть копию проверки с новым статусом."""
    from copy import replace
    return replace(check, status=status)
