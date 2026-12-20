"""Exercise 2 · Friends in common"""


def in_common(a, b):
    return sorted(set(a) & set(b))
