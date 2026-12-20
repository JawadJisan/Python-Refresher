"""Exercise 1 · A table that fits its data"""


def format_table(rows):
    name_w = max(len(name) for name, _ in rows)
    price_w = max(len(f"{price:.2f}") for _, price in rows)
    lines = []
    for name, price in rows:
        lines.append(f"{name:<{name_w}}  {price:>{price_w}.2f}")
    return "\n".join(lines)
