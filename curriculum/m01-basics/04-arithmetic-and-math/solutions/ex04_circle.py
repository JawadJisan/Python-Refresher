"""Exercise 4 · Circle maths"""

import math


def circle_area(radius):
    return round(math.pi * radius**2, 2)


def distance(x1, y1, x2, y2):
    return round(math.hypot(x2 - x1, y2 - y1), 2)
