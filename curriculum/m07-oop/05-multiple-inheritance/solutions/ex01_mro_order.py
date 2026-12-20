"""Exercise 1 · Predict the MRO"""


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


EXPECTED = ["Student", "Family", "School", "Person", "Sports", "object"]


def mro_names(cls):
    return [c.__name__ for c in cls.__mro__]
