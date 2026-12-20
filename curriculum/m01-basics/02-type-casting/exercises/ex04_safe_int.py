"""Exercise 4 · Convert, or fall back

Write `safe_int(text, default=0)` that returns `int(text)` when `text`
looks like a whole number (optionally with a leading "-" and surrounding
spaces), and returns `default` otherwise. Don't use try/except yet:
use string methods.

    safe_int("42")         ->  42
    safe_int(" -7 ")       ->  -7
    safe_int("4.2")        ->  0
    safe_int("abc", -1)    ->  -1

Hint: "123".isdigit() is True; "-123".isdigit() is False.
      str.removeprefix("-") removes one leading "-".
"""


def safe_int(text, default=0):
    # TODO
    pass
