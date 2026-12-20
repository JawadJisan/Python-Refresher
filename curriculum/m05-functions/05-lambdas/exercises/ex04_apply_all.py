"""Exercise 4 · A pipeline of small functions

Write `pipeline(value, *steps)` that passes value through each step function
in order and returns the final result.

    pipeline("  Hello World ", str.strip, str.lower, lambda s: s.replace(" ", "-"))
    -> "hello-world"
    pipeline(5) -> 5
"""


def pipeline(value, *steps):
    # TODO
    pass
