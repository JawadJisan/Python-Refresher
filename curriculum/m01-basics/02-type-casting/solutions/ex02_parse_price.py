"""Exercise 2 · Parse a price"""


def parse_price(text):
    cleaned = text.strip().replace("$", "").replace(",", "")
    return float(cleaned)
