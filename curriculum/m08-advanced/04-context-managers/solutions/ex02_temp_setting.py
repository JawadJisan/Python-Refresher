"""Exercise 2 · Temporarily change a value"""

_MISSING = object()


class temporarily:  # noqa: N801  (lowercase: it's used like a function)
    def __init__(self, obj, key, value):
        self.obj = obj
        self.key = key
        self.value = value

    def __enter__(self):
        self.old = self.obj.get(self.key, _MISSING)
        self.obj[self.key] = self.value
        return self.obj

    def __exit__(self, exc_type, exc, tb):
        if self.old is _MISSING:
            del self.obj[self.key]
        else:
            self.obj[self.key] = self.old
        return False
