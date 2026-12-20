"""Exercise 1 · Hash triangle"""


def triangle(n):
    rows = []
    for i in range(1, n + 1):
        rows.append("#" * i)
    return "\n".join(rows)
