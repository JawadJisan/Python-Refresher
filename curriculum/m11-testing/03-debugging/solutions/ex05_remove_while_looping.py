"""Exercise 5 · Items that survive removal

Build the list of words to keep, then assign it to the slice words[:],
which replaces the contents of the SAME list object (callers see it).
"""


def drop_short(words, min_len):
    words[:] = [word for word in words if len(word) >= min_len]
