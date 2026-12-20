"""Exercise 3 · Years to double"""


def years_to_double(rate_percent):
    if rate_percent <= 0:
        raise ValueError("rate must be positive")
    balance, years = 1.0, 0
    while balance < 2:
        balance *= 1 + rate_percent / 100
        years += 1
    return years
