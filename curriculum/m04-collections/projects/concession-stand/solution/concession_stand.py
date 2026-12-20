"""Concession stand: reference solution."""

from collections import Counter

MENU = {
    "popcorn": 3.00,
    "hotdog": 3.50,
    "soda": 2.00,
    "nachos": 4.25,
    "candy": 1.50,
    "pretzel": 2.75,
}


def format_menu(menu):
    return "\n".join(f"{item.title():<10}${price:.2f}" for item, price in menu.items())


def add_to_order(order, text, menu):
    item = text.strip().lower()
    if item in menu:
        order.append(item)
        return True
    return False


def order_total(order, menu):
    return round(sum(menu[item] for item in order), 2)


def receipt(order, menu):
    if not order:
        return "Nothing ordered."
    lines = []
    for item, count in Counter(order).items():
        lines.append(f"{count} x {item.title()}: ${count * menu[item]:.2f}")
    lines.append(f"Total: ${order_total(order, menu):.2f}")
    return "\n".join(lines)


def main():
    print(format_menu(MENU))
    order = []
    while True:
        text = input("Select an item (q to finish): ").strip()
        if text.lower() == "q":
            break
        if not add_to_order(order, text, MENU):
            print(f"Sorry, we don't have {text}.")
    print(receipt(order, MENU))


if __name__ == "__main__":
    main()
