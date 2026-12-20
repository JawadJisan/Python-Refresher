"""Exercise 3 · Pass everything through

Write `call_with_log(func, *args, **kwargs)` that calls func with exactly the
arguments it received and returns a tuple (result, description), where
description is "<func name>(<n> args, <m> kwargs)".

    call_with_log(pow, 2, 10)                 -> (1024, "pow(2 args, 0 kwargs)")
    call_with_log(sorted, [3, 1], reverse=True) -> ([3, 1], "sorted(1 args, 1 kwargs)")

func.__name__ gives a function's name.
"""


def call_with_log(func):  # TODO
    pass
