"""Exercise 1 · Roll some dice"""

import random


def roll_dice(n, sides=6, rng=random):
    return [rng.randint(1, sides) for _ in range(n)]
