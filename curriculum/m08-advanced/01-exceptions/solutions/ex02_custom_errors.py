"""Exercise 2 · A custom exception hierarchy"""


class InventoryError(Exception):
    pass


class OutOfStock(InventoryError):
    def __init__(self, item, requested, available):
        super().__init__(f"{item}: only {available} left")
        self.item = item
        self.requested = requested


class UnknownItem(InventoryError):
    pass


def take(stock, item, qty):
    if item not in stock:
        raise UnknownItem(item)
    available = stock[item]
    if qty > available:
        raise OutOfStock(item, qty, available)
    stock[item] = available - qty
    return stock[item]
