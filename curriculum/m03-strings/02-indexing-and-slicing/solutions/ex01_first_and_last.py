"""Exercise 1 · First and last"""


def first_and_last(s):
    if len(s) <= 1:
        return s
    return s[0] + s[-1]
