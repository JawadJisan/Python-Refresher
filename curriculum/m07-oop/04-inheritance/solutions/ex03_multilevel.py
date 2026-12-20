"""Exercise 3 · A three-level chain"""


class Vehicle:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name}: {self.price}"


class Truck(Vehicle):
    def __init__(self, name, price, capacity):
        super().__init__(name, price)
        self.capacity = capacity

    def describe(self):
        return f"{super().describe()}, carries {self.capacity}t"


class PickupTruck(Truck):
    def __init__(self, name, price, capacity, seats):
        super().__init__(name, price, capacity)
        self.seats = seats

    def describe(self):
        return f"{super().describe()}, seats {self.seats}"
