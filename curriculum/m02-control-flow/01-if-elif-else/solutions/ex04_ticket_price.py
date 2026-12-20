"""Exercise 4 · Cinema ticket"""


def ticket_price(age, is_student=False):
    if age < 5:
        return 0
    elif age < 18:
        return 8
    elif age >= 65:
        return 7
    elif is_student:
        return 9
    return 12
