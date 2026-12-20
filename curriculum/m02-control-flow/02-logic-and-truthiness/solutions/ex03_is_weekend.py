"""Exercise 3 · Weekend check"""


def is_weekend(day):
    return day.strip().lower() in ("sat", "sun")
