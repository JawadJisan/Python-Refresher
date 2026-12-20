"""Exercise 2 · A custom exception hierarchy

Create:

    class InventoryError(Exception)            the app's base error
    class OutOfStock(InventoryError)           store .item and .requested
                                               message: "<item>: only <available> left"
    class UnknownItem(InventoryError)

Then `take(stock, item, qty)` subtracts qty from stock[item] and returns the
remaining count. Raise UnknownItem(item) for missing items and OutOfStock when
qty > available (leave stock unchanged).

    stock = {"pen": 3}
    take(stock, "pen", 2) -> 1
    take(stock, "pen", 5) -> OutOfStock("pen: only 1 left")
"""


def take(stock, item, qty):
    # TODO
    pass
