"""Exercise 2 · Replace the type-checking chain"""

import math


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2


def total_area(shapes):
    return round(sum(shape.area() for shape in shapes), 2)
