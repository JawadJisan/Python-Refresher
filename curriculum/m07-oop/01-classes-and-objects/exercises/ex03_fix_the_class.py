"""Exercise 3 · Fix the class

This Laptop class has three classic bugs: a misspelled constructor, a method
without self, and a method that forgets `self.`. Fix them so:

    lap = Laptop("Dell", 16)
    lap.run()        -> "Running laptop: Dell"
    lap.upgrade(16)  -> memory becomes 32, returns 32
"""


class Laptop:
    def __int__(self, brand, memory):
        self.brand = brand
        self.memory = memory

    def run():
        return f"Running laptop: {self.brand}"

    def upgrade(self, extra):
        memory = self.memory + extra
        return memory
