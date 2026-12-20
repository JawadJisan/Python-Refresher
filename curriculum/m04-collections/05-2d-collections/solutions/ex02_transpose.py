"""Exercise 2 · Transpose"""


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]
