"""Exercise 1 · Fix the shared cart"""


class Shop:
    def __init__(self, buyer):
        self.buyer = buyer
        self.cart = []

    def add_to_cart(self, item):
        self.cart.append(item)
