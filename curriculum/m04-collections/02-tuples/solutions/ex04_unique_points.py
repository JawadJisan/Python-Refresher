"""Exercise 4 · Count unique points"""


def count_unique(points):
    seen = set()
    for point in points:
        seen.add(tuple(point))
    return len(seen)
