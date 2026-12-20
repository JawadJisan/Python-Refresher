"""Exercise 2 · Distance between points"""

import math


def distance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return round(math.hypot(x2 - x1, y2 - y1), 2)
