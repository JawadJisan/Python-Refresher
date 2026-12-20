"""Exercise 3 · Write your own `suppress`

Write a class `ignore(*exception_types)` that swallows the listed exception
types inside its with-block (and records the swallowed exception on
`self.error`, else None). Other exceptions propagate.

    with ignore(KeyError) as guard:
        {}["missing"]
    guard.error -> KeyError('missing')

Hint: __exit__ returns True to suppress. issubclass(exc_type, self.types).
"""


class ignore:  # noqa: N801
    def __init__(self, *exception_types):
        self.types = exception_types
        self.error = None

    # TODO
