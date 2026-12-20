"""Exercise 4 · A pipeline of small functions"""


def pipeline(value, *steps):
    for step in steps:
        value = step(value)
    return value
