"""Exercise 3 · Fix the class"""


class Laptop:
    def __init__(self, brand, memory):
        self.brand = brand
        self.memory = memory

    def run(self):
        return f"Running laptop: {self.brand}"

    def upgrade(self, extra):
        self.memory = self.memory + extra
        return self.memory
