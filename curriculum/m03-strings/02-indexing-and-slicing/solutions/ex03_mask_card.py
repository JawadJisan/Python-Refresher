"""Exercise 3 · Mask a card number"""


def mask_card(number):
    digits = number.replace(" ", "")
    return "*" * (len(digits) - 4) + digits[-4:]
