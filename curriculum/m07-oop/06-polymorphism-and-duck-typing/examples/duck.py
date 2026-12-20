import math
from typing import Protocol


class Cat:
    def make_sound(self):
        return "Meow"


class Dog:
    def make_sound(self):
        return "Woof"


class Robot:                                  # not an animal at all...
    def make_sound(self):
        return "Beep"


for thing in [Cat(), Dog(), Robot()]:         # ...but it quacks, so it works
    print(type(thing).__name__, thing.make_sound())


class HasArea(Protocol):                      # a TS-style interface for type checkers
    def area(self) -> float: ...


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r**2


def total_area(shapes: list[HasArea]) -> float:
    return sum(s.area() for s in shapes)


print(round(total_area([Square(2), Circle(1)]), 2))

for item in [Square(3), "not a shape"]:
    try:                                      # EAFP
        print(item.area())
    except AttributeError:
        print(f"{item!r} has no area")
