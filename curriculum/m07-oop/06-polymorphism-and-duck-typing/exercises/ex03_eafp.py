"""Exercise 3 · Ask forgiveness, not permission

Write `describe_all(items)` that returns a list of strings: for each item,
call item.describe(); if the item has no describe method (AttributeError),
use "<TypeName> (no description)" instead.

    class Pen:
        def describe(self): return "a pen"

    describe_all([Pen(), 42]) -> ["a pen", "int (no description)"]

Use try/except AttributeError, not hasattr.
"""


def describe_all(items):
    # TODO
    pass
