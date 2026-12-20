"""Exercise 3 · Fix the IndexError

`last_item(items)` should return the last element of a non-empty list:

    last_item(["a", "b", "c"])  ->  "c"

It raises IndexError: list index out of range. Fix it.
Bonus: Python has a neat way to index from the end. Can you use it?
"""


def last_item(items):
    return items[len(items)]
