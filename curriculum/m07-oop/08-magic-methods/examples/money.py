from functools import total_ordering


@total_ordering
class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount:,.2f} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if not isinstance(other, Money) or other.currency != self.currency:
            return NotImplemented
        return self.amount < other.amount

    def __add__(self, other):
        if not isinstance(other, Money) or other.currency != self.currency:
            return NotImplemented
        return Money(self.amount + other.amount, self.currency)

    def __bool__(self):
        return self.amount != 0


prices = [Money(12.5), Money(3), Money(7.25)]
print(prices)                                   # uses __repr__
print(f"cheapest: {min(prices)}")               # __lt__ + __str__
print(sum(prices, Money(0)), Money(3) == Money(3), Money(3) >= Money(2))
print(len({Money(1), Money(1)}), bool(Money(0)))
try:
    Money(1) + 5
except TypeError as err:
    print("TypeError:", err)
