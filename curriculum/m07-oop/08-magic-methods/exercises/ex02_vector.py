"""Exercise 2 · Operator overloading

Give `Vector(x, y)`:

    v + w      -> a new Vector with the components added
    v * 3      -> a new Vector scaled by a number (int or float)
    3 * v      -> the same (implement __rmul__)
    abs(v)     -> the length, sqrt(x**2 + y**2)
    __repr__   -> "Vector(1, 2)";  __eq__ as in exercise 1

    Vector(1, 2) + Vector(3, 4) -> Vector(4, 6)
    abs(Vector(3, 4)) -> 5.0
"""

import math


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # TODO
