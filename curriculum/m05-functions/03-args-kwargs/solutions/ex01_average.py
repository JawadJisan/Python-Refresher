"""Exercise 1 · Average of any count"""


def average(*numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
