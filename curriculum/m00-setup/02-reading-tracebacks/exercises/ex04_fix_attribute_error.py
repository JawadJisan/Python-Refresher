"""Exercise 4 · Fix the AttributeError

`shout(words)` should sort the words and return them joined
in UPPERCASE with spaces:

    shout(["world", "hello"])  ->  "HELLO WORLD"

It crashes with: AttributeError: 'NoneType' object has no attribute ...
Hint: what does `list.sort()` return? Compare it with `sorted(list)`.
"""


def shout(words):
    ordered = words.sort()
    return " ".join(ordered).upper()
