"""Exercise 2 · Replace the type-checking chain

`total_area` below checks types one by one, so every new shape means editing
it. Refactor: give Square and Circle an `area()` method each, and make
total_area just sum shape.area(). Round the total to 2 decimals.

    total_area([Square(2), Circle(1)]) -> 7.14
"""

import math


class Square:
    def __init__(self, side):
        self.side = side


class Circle:
    def __init__(self, radius):
        self.radius = radius


def total_area(shapes):
    total = 0
    for s in shapes:  # TODO: replace this chain with polymorphism
        if isinstance(s, Square):
            total += s.side**2
        elif isinstance(s, Circle):
            total += math.pi * s.radius**2
    return round(total, 2)
