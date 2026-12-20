"""Exercise 2 · Count the calls

Write a decorator `count_calls` that counts how many times the decorated
function is called, stored on the wrapper as `.calls` (starting at 0).

    @count_calls
    def ping(): return "pong"

    ping(); ping()
    ping.calls -> 2
"""

import functools


def count_calls(func):
    # TODO
    pass
