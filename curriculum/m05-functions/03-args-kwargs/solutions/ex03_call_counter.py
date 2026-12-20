"""Exercise 3 · Pass everything through"""


def call_with_log(func, *args, **kwargs):
    result = func(*args, **kwargs)
    return result, f"{func.__name__}({len(args)} args, {len(kwargs)} kwargs)"
