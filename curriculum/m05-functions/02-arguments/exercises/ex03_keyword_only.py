"""Exercise 3 · Keyword-only flags

Write `format_price(amount, *, currency="$", decimals=2)` that returns the
amount with the currency symbol in front and the given number of decimals.
`currency` and `decimals` must be keyword-only: calling
format_price(5, "EUR") must raise TypeError.

    format_price(3.5)                        -> "$3.50"
    format_price(3.5, currency="EUR ")       -> "EUR 3.50"
    format_price(1234.5678, decimals=0)      -> "$1235"
"""


def format_price(amount, currency="$", decimals=2):  # TODO: make the last two keyword-only
    pass
