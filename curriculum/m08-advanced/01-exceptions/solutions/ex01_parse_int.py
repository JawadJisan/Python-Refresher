"""Exercise 1 · Catch the right exception"""


def parse_int(text, default=None):
    try:
        return int(text)
    except ValueError:
        return default
