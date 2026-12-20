"""Exercise 1 · Min and max together"""


def min_max(numbers):
    if not numbers:
        return None
    return min(numbers), max(numbers)
