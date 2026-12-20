# abstract base class
from abc import ABC, abstractmethod

""" 
হাই লেভেল থেকে আমরা বলে দিচ্ছি যে ক্লাসের গঠন কি রকম হবে। 
যেমন এনিমেল ক্লাস টা যে অন্য ক্লাস ইনহেরিট করবে সেই ক্লাসকে অবশ্যই এনিমেল ক্লাস এর ইট এবং মুব মেথড় গুলো ব্যবহার করতেই হবে। যা আমরা এনিমেল ক্লাস এ বলে দিচ্ছি যে অন্য ক্লাস আমাকে ব্যবহার করবে অবশ্যই এই মেথড় গুলো তাকে তার মতো করে দিতে হবে। এটাই abstract
 """

class Animal(ABC):
    @abstractmethod #enforce all derived class to have a eat method
    def eat(self):
        print("I need food")
    @abstractmethod
    def move(self):
        pass

class Monkey(Animal):
    def __init__(self, name):
        self.categroy = "Monkey"
        self.name = name
        super().__init__()
    def eat(self):
        return super().eat()
        # print("Hay nana. i am eating banana")
    def move(self):
        return super().move()

laika = Monkey("Laika")
laika.eat()
