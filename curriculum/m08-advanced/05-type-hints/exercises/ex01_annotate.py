"""Exercise 1 · Annotate the functions

Add type hints (the code itself already works):

    average(numbers)       numbers: list[float]          returns float
    find_user(users, name) users: dict[str, int], name: str
                           returns int | None
    split_name(full)       full: str                      returns tuple[str, str]

The tests read the hints with typing.get_type_hints.
"""


def average(numbers):
    return sum(numbers) / len(numbers)


def find_user(users, name):
    return users.get(name)


def split_name(full):
    first, _, last = full.partition(" ")
    return first, last
