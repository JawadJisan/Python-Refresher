"""Exercise 5 · Unique initials (set comprehension)"""


def initials(names):
    return {name[0].upper() for name in names if name}
