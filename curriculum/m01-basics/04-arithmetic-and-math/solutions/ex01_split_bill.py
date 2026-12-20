"""Exercise 1 · Split the bill"""


def split_bill(total, people, tip_percent=10):
    with_tip = total * (1 + tip_percent / 100)
    return round(with_tip / people, 2)
