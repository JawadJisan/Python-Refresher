"""Exercise 2 · Bare except, == None, not ... in (E722, E711, E713)

Clean up these three findings without changing behaviour:

  - E722: `except:` also catches KeyboardInterrupt and SystemExit. Catch
    only what int() raises for bad input: ValueError and TypeError.
  - E711: compare with None using `is` / `is not`.
  - E713: write `x not in y`, not `not x in y`.

    to_int("42") -> 42      to_int("4x", 0) -> 0      to_int(None, -1) -> -1
    check(None, {"a"}) -> "missing"
    check("b", {"a"})  -> "not allowed"
    check("a", {"a"})  -> "ok"
"""


def to_int(text, default=None):
    try:
        return int(text)
    except:
        return default


def check(value, allowed):
    if value == None:
        return "missing"
    if not value in allowed:
        return "not allowed"
    return "ok"
