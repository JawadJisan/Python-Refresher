"""Exercise 1 · Annotate the functions"""


def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def find_user(users: dict[str, int], name: str) -> int | None:
    return users.get(name)


def split_name(full: str) -> tuple[str, str]:
    first, _, last = full.partition(" ")
    return first, last
