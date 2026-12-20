"""Exercise 1 · Swap the ends"""


def swap_ends(items):
    if len(items) < 2:
        return list(items)
    first, *middle, last = items
    return [last, *middle, first]
