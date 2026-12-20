"""Exercise 3 · Every path returns"""


def describe_temp(celsius):
    if celsius >= 30:
        return "hot"
    elif celsius >= 15:
        return "pleasant"
    return "cold"
