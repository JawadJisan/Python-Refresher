"""Exercise 4 · Order label"""


def order_label(order_id, customer, items):
    word = "item" if items == 1 else "items"
    return f"#{order_id:05d} | {customer.upper():<10} | {items} {word}"
