"""Exercise 4 · The middle"""


def middle(s):
    half = len(s) // 2
    if len(s) % 2:
        return s[half]
    return s[half - 1 : half + 1]
