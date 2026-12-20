"""Exercise 3 · Missing numbers"""


def missing(numbers, n):
    return sorted(set(range(1, n + 1)) - set(numbers))
