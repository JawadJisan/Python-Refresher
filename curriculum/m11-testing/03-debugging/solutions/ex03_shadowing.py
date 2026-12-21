"""Exercise 3 · 'list' object is not callable

Assigning to `list` inside the function hides the built-in for the whole
function, so list(items) calls the sorted list. Use a different name.
"""


def summary(items):
    cleaned = sorted(item.strip() for item in items)
    unique = sorted(set(cleaned))
    return f"{', '.join(unique)} ({len(unique)} unique of {len(list(items))})"
