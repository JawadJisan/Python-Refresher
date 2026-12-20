"""Exercise 2 · A frozen, validated value object"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    amount: float
    currency: str = "USD"

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("amount can't be negative")
        code = self.currency
        if not (len(code) == 3 and code.isalpha() and code.isupper()):
            raise ValueError(f"bad currency code: {code!r}")

    def add(self, other):
        if other.currency != self.currency:
            raise ValueError("currencies differ")
        return Money(self.amount + other.amount, self.currency)
