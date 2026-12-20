"""Exercise 2 · Longest word"""


def longest_word(words):
    return max(words, key=len, default=None)
