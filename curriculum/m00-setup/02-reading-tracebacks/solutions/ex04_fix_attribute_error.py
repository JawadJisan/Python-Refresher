"""Exercise 4 · Fix the AttributeError"""


def shout(words):
    ordered = sorted(words)  # list.sort() sorts in place and returns None
    return " ".join(ordered).upper()
