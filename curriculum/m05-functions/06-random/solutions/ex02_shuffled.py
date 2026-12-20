"""Exercise 2 · Shuffle without touching the original"""

import random


def shuffled(items, rng=random):
    copy = list(items)
    rng.shuffle(copy)
    return copy
