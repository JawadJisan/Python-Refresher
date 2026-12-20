"""Exercise 1 · Remove every copy"""


def without(items, value):
    result = []
    for item in items:
        if item != value:
            result.append(item)
    return result
