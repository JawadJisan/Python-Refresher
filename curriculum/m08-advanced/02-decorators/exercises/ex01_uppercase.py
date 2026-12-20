"""Exercise 1 · Your first decorator

Write a decorator `uppercase` that makes the decorated function return its
(string) result in UPPERCASE. It must work with any arguments and keep the
original function's __name__ (use functools.wraps).

    @uppercase
    def greet(name, punctuation="!"):
        return f"hello {name}{punctuation}"

    greet("ada")              -> "HELLO ADA!"
    greet.__name__            -> "greet"
"""

import functools


def uppercase(func):
    # TODO
    pass
