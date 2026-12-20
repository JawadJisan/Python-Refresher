"""Exercise 4 · Halving rounds"""


def halving_rounds(numbers):
    rounds = 0
    while all(n % 2 == 0 for n in numbers):
        halved = []
        for n in numbers:
            halved.append(n // 2)
        numbers = halved  # a new list; the caller's list is untouched
        rounds += 1
    return rounds
