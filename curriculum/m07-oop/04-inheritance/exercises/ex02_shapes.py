"""Exercise 2 · A family of shapes

Write a base class `Shape(name)` with:
    area()       raises NotImplementedError (each shape must override it)
    describe()   returns "<name> with area <area rounded to 2>"

and two children that call super().__init__ with their name:
    Rectangle(width, height)   name "rectangle"
    Circle(radius)             name "circle" (use math.pi)

    Circle(1).describe()       -> "circle with area 3.14"
    Shape("blob").area()       -> NotImplementedError
"""

import math


class Shape:
    pass  # TODO


class Rectangle(Shape):
    pass  # TODO


class Circle(Shape):
    pass  # TODO
