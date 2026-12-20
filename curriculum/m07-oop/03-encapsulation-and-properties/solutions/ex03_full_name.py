"""Exercise 3 · A property with a setter that splits"""


class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @full_name.setter
    def full_name(self, value):
        first, sep, last = value.strip().partition(" ")
        if not sep or not last:
            raise ValueError("need a first and a last name")
        self.first, self.last = first, last
