"""Exercise 3 · Anagrams"""

from collections import Counter


def is_anagram(a, b):
    return Counter(a.lower().replace(" ", "")) == Counter(b.lower().replace(" ", ""))
