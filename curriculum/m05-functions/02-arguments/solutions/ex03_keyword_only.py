"""Exercise 3 · Keyword-only flags"""


def format_price(amount, *, currency="$", decimals=2):
    return f"{currency}{amount:.{decimals}f}"
