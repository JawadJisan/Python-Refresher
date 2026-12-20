"""Exercise 1 · One loop, many classes"""


class Animal:
    sound = "..."

    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} says {self.sound}"


class Cat(Animal):
    sound = "Meow"


class Dog(Animal):
    sound = "Woof"


class Cow(Animal):
    sound = "Moo"


def chorus(animals):
    return [animal.speak() for animal in animals]
