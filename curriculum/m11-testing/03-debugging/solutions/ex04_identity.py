"""Exercise 4 · Same value, different object

Two lists with the same items are equal (==) but are different objects,
so `is` is False. Compare values with ==.
"""


def count_matches(rows, target):
    return sum(1 for row in rows if row == target)
