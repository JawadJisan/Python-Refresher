"""Exercise 1 · An infinite generator"""

import itertools


def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def first_n(n):
    return list(itertools.islice(fibonacci(), n))
