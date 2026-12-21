"""Exercise 3 · Modern Python (UP006, UP045, UP031, B006)

Ruff's UP rules upgrade old syntax, and B006 is a real bug:

  - List[str] / Dict[str, float]   -> list[str] / dict[str, float]
    (and drop the typing import)
  - Optional[float]                -> float | None
  - "%s: %.2f" % (a, b)            -> f"{a}: {b:.2f}"
  - basket: list[str] = []         -> a None default (B006, M11 debugging!)

    add_item("tea")                       -> ["tea"]
    add_item("jam")                       -> ["jam"]   (a new list each call)
    receipt({"tea": 3.5, "jam": 2})       -> "tea: 3.50\njam: 2.00\ntotal: 5.50"
    receipt({"tea": 3.5}, discount=0.5)   -> "tea: 3.50\ntotal: 3.00"
"""

from typing import Dict, List, Optional


def add_item(item: str, basket: List[str] = []) -> List[str]:
    basket.append(item)
    return basket


def receipt(prices: Dict[str, float], discount: Optional[float] = None) -> str:
    lines = []
    for name, price in prices.items():
        lines.append("%s: %.2f" % (name, price))
    total = sum(prices.values()) - (discount or 0)
    lines.append("total: %.2f" % total)
    return "\n".join(lines)
