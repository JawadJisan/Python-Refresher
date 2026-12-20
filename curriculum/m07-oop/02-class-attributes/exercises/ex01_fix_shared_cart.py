"""Exercise 1 · Fix the shared cart

Every Shop shares one cart because `cart` is a class attribute. Fix it so
each shop has its own cart. Keep `add_to_cart` working.

    a, b = Shop("a"), Shop("b"); a.add_to_cart("pen")
    b.cart -> []
"""


class Shop:
    cart = []  # TODO: this list is shared by every Shop!

    def __init__(self, buyer):
        self.buyer = buyer

    def add_to_cart(self, item):
        self.cart.append(item)
