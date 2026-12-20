"""Exercise 2 · Describe JSON with TypedDict and Literal"""

from collections import Counter
from typing import Literal, TypedDict

Status = Literal["pending", "paid", "shipped"]


class Order(TypedDict):
    id: int
    status: Status
    items: list[str]


def summarize(orders: list[Order]) -> dict[str, int]:
    return dict(Counter(order["status"] for order in orders))
