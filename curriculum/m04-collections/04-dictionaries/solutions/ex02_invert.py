"""Exercise 2 · Invert a dict"""


def invert(d):
    result = {}
    for key, value in d.items():
        result.setdefault(value, []).append(key)
    return result
