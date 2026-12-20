import store
from store import add_item, apply_discount, cart_total

cart = {}
add_item(cart, "book", 12.5)
add_item(cart, "pen", 1.2)
print("total:", cart_total(cart))
print("with 10% off:", apply_discount(cart_total(cart), 10))
print("public API:", store.__all__)
print("submodule loaded by __init__:", store.pricing.__name__)
