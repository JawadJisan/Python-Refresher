"""Shopping cart: reference solution."""


def add_item(cart, name, price, qty=1):
    if qty < 1:
        raise ValueError("quantity must be at least 1")
    if price < 0:
        raise ValueError("price can't be negative")
    key = name.strip().lower()
    if key in cart:
        cart[key]["qty"] += qty
    else:
        cart[key] = {"price": price, "qty": qty}


def remove_item(cart, name, qty=None):
    key = name.strip().lower()
    item = cart[key]  # KeyError if missing
    if qty is None or item["qty"] - qty <= 0:
        del cart[key]
    else:
        item["qty"] -= qty


def cart_total(cart):
    return round(sum(item["price"] * item["qty"] for item in cart.values()), 2)


def format_cart(cart):
    if not cart:
        return "Your cart is empty."
    lines = []
    for name, item in cart.items():
        line_total = item["price"] * item["qty"]
        lines.append(f"{name.title()} x{item['qty']}: ${line_total:.2f}")
    lines.append(f"Total: ${cart_total(cart):.2f}")
    return "\n".join(lines)


def main():
    cart = {}
    while True:
        name = input("Item (or q to quit): ").strip()
        if name.lower() == "q":
            break
        price = float(input("Price: "))
        qty = int(input("Quantity: "))
        add_item(cart, name, price, qty)
    print(format_cart(cart))


if __name__ == "__main__":
    main()
