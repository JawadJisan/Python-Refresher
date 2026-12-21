"""Exercise 3 · 'list' object is not callable

    summary(["b", " a", "b "])  -> "a, b (2 unique of 3)"

It crashes with TypeError: 'list' object is not callable. Read the
traceback, work out which name stopped meaning what you expected, and
rename it. (Results are sorted and stripped.)
"""


def summary(items):
    list = sorted(item.strip() for item in items)
    unique = sorted(set(list))
    return f"{', '.join(unique)} ({len(unique)} unique of {len(list(items))})"
