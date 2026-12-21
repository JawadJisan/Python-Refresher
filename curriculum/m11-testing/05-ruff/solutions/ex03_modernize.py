"""Exercise 3 · Modern Python (UP006, UP045, UP031, B006)"""


def add_item(item: str, basket: list[str] | None = None) -> list[str]:
    if basket is None:
        basket = []
    basket.append(item)
    return basket


def receipt(prices: dict[str, float], discount: float | None = None) -> str:
    lines = [f"{name}: {price:.2f}" for name, price in prices.items()]
    total = sum(prices.values()) - (discount or 0)
    lines.append(f"total: {total:.2f}")
    return "\n".join(lines)
