"""Exercise 3 · Sort like a human"""


def alpha_sort(words):
    return sorted(words, key=str.lower)
