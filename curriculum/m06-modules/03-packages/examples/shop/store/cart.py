from .pricing import _round_to_cents   # relative import: same package


def add_item(cart, name, price):
    cart[name] = cart.get(name, 0) + price


def cart_total(cart):
    return _round_to_cents(sum(cart.values()))
