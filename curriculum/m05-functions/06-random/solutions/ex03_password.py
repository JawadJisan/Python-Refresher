"""Exercise 3 · A random password"""

import secrets
import string


def make_password(length=12, rng=None):
    if length < 3:
        raise ValueError("length must be at least 3")
    rng = rng or secrets.SystemRandom()
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    chars = [rng.choice(pool) for pool in pools]
    everything = "".join(pools)
    chars += [rng.choice(everything) for _ in range(length - 3)]
    rng.shuffle(chars)
    return "".join(chars)
