"""Exercise 2 · Bare except, == None, not ... in (E722, E711, E713)"""


def to_int(text, default=None):
    try:
        return int(text)
    # Python 3.14 allows dropping the brackets around several exception types,
    # and `ruff format` does that. On older Pythons write `except (ValueError, TypeError):`.
    except ValueError, TypeError:
        return default


def check(value, allowed):
    if value is None:
        return "missing"
    if value not in allowed:
        return "not allowed"
    return "ok"
