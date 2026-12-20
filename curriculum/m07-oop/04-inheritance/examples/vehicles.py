class Vehicle:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, price={self.price})"

    def describe(self):
        return f"{self.name} costs {self.price}"


class Bus(Vehicle):
    def __init__(self, name, price, seats):
        super().__init__(name, price)
        self.seats = seats

    def describe(self):
        return super().describe() + f" and seats {self.seats}"


class ACBus(Bus):
    def __init__(self, name, price, seats, temperature):
        super().__init__(name, price, seats)
        self.temperature = temperature

    def describe(self):
        return super().describe() + f", cooled to {self.temperature}C"


green_line = ACBus("Green Line", 505_555, 40, 22)
print(green_line)                       # __repr__ inherited from Vehicle
print(green_line.describe())            # each level adds its part
print(isinstance(green_line, Vehicle), issubclass(ACBus, Bus))
print([cls.__name__ for cls in ACBus.__mro__])
