def item_total(item):
    return item["price"] * item["qty"]


def cart_total(cart):
    total = 0
    for item in cart:
        total = total + item_total(item)
    return total


cart = [
    {"name": "Tea", "price": 3, "qty": 2},
    {"name": "Cake", "qty": 1},  # oops: no price
]

# Read the traceback from the bottom: KeyError 'price', in item_total, called from cart_total
print(cart_total(cart))
