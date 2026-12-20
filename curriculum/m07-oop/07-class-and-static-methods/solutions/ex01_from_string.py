"""Exercise 1 · An alternative constructor"""


class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __eq__(self, other):
        return (self.amount, self.currency) == (other.amount, other.currency)

    @classmethod
    def from_string(cls, text):
        parts = text.split()
        if len(parts) != 2:
            raise ValueError(f"expected '<amount> <currency>', got {text!r}")
        amount, currency = parts
        return cls(float(amount), currency.upper())
