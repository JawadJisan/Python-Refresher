"""Exercise 4 · A helper with a readable failure message

When a test compares two big lists, "assert a == b" isn't much help. Write
`assert_same_items(actual, expected)`, which ignores order and:

  - returns None when both contain the same items (counting duplicates)
  - otherwise raises AssertionError with a message like

        missing: ['kiwi'] | unexpected: ['plum']

    (both lists sorted; leave out a part when it's empty, so just
    "missing: ['kiwi']" or "unexpected: ['plum']").

Hint: collections.Counter subtracts counts: Counter(a) - Counter(b).
"""

from collections import Counter


def assert_same_items(actual, expected):
    # TODO
    pass
