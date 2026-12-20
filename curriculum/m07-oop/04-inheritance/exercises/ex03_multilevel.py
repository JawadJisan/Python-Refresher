"""Exercise 3 · A three-level chain

Build Vehicle -> Truck -> PickupTruck:

    Vehicle(name, price)         describe() -> "<name>: <price>"
    Truck(name, price, capacity) describe() -> parent's text + ", carries <capacity>t"
    PickupTruck(name, price, capacity, seats)
                                 describe() -> parent's text + ", seats <seats>"

Each level must call super() for both __init__ and describe().

    PickupTruck("Hilux", 40000, 1, 5).describe()
    -> "Hilux: 40000, carries 1t, seats 5"
"""


class Vehicle:
    pass  # TODO


class Truck(Vehicle):
    pass  # TODO


class PickupTruck(Truck):
    pass  # TODO
