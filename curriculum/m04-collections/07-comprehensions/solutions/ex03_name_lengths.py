"""Exercise 3 · Name lengths (dict comprehension)"""


def name_lengths(names):
    return {name.strip(): len(name.strip()) for name in names if name.strip()}
