"""Exercise 2 · Pluralize"""


def pluralize(count, word):
    return f"{count} {word}{'' if count == 1 else 's'}"
