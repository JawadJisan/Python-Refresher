"""Exercise 2 · Describe JSON with TypedDict and Literal

An API returns orders like {"id": 7, "status": "paid", "items": ["pen"]}.

1. Define `Status = Literal["pending", "paid", "shipped"]`
2. Define `class Order(TypedDict)` with id: int, status: Status, items: list[str]
3. Write `summarize(orders: list[Order]) -> dict[str, int]` that counts orders
   per status (only statuses that appear).

    summarize([{"id": 1, "status": "paid", "items": []}]) -> {"paid": 1}
"""

from typing import Literal, TypedDict


def summarize(orders):
    # TODO
    pass
