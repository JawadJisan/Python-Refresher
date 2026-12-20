"""Exercise 3 · Write your own `suppress`"""


class ignore:  # noqa: N801
    def __init__(self, *exception_types):
        self.types = exception_types
        self.error = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None and issubclass(exc_type, self.types):
            self.error = exc
            return True
        return False
