# Poly --> many (multiple)
# Morph --> shape


class Animal:
    def __init__(self,name):
        self.name = name
    
    def makeSound(self):
        print("Animal making some sound")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    
    def makeSound(self):
        print("Meow Meow")

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    
    def makeSound(self):
        print("Gheu Gheu")

class Goat(Animal):
    def __init__(self, name):
        super().__init__(name)

cat = Cat("Maklu Cat")
print(cat)
cat.makeSound()

dog = Dog("Tiger")
dog.makeSound()

messi = Goat("L.M")
messi.makeSound()

# Example: Shape

from math import pi

class Shape:
    def __init__(self,name,):
        self.name= name


    
class Rectangle(Shape):
    def __init__(self, name, length, width):
        self.length = length
        self.width = width
        super().__init__(name)
    
    def area(self):
        return self.length * self.width

        
class Circle(Shape):
    def __init__(self, name, radius):
        self.radius = radius
        super().__init__(name)
    
    def area(self):
        return pi * self.radius * self.radius

