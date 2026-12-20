"""Exercise 1 · An alternative constructor

Write a class `Money(amount, currency)` with:

    @classmethod from_string(cls, text)
        "12.50 USD" -> Money(12.5, "USD")   (amount is a float, currency uppercased)
        anything that isn't "<number> <code>" raises ValueError
    __eq__ is given so tests can compare objects.

Return cls(...) so subclasses work.
"""


class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __eq__(self, other):
        return (self.amount, self.currency) == (other.amount, other.currency)

    # TODO: from_string
