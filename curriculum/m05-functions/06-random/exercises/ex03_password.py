"""Exercise 3 · A random password

Write `make_password(length=12, rng=None)` that returns a password of the
given length made from letters and digits, guaranteed to contain at least
one lowercase letter, one uppercase letter and one digit. length < 3 raises
ValueError.

Use `secrets.SystemRandom()` when rng is None (secure!), otherwise the rng
passed in (tests pass a seeded random.Random).

Hint: pick one char from each required group, fill the rest from all of
them, then shuffle the list and join it.
"""

import secrets
import string


def make_password(length=12, rng=None):
    # TODO
    pass
