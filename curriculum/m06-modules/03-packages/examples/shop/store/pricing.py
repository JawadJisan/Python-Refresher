def apply_discount(price, percent):
    return round(price * (1 - percent / 100), 2)


def _round_to_cents(value):          # leading underscore: internal helper
    return round(value, 2)
