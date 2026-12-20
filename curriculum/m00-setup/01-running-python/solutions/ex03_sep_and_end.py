"""Exercise 3 · sep and end"""


def print_date(day, month, year):
    print(day, month, year, sep="/")


def print_loading():
    print("Loading", end="")
    print(".", end="")
    print("..")
