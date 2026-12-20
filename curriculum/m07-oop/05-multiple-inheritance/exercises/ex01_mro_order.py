"""Exercise 1 · Predict the MRO

Given the classes below, write `mro_names(cls)` that returns the list of
class names in cls.__mro__ (e.g. ["Student", "Family", ..., "object"]).

Then fill in EXPECTED with what you think mro_names(Student) returns BEFORE
running anything. The test checks both.
"""


class Person:
    pass


class Family(Person):
    pass


class School(Person):
    pass


class Sports:
    pass


class Student(Family, School, Sports):
    pass


EXPECTED = []  # TODO: your prediction, e.g. ["Student", ...]


def mro_names(cls):
    # TODO
    pass
