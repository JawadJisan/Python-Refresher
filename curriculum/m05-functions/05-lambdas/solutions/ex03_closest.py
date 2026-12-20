"""Exercise 3 · Closest value"""


def closest(numbers, target):
    return min(numbers, key=lambda n: abs(n - target), default=None)
