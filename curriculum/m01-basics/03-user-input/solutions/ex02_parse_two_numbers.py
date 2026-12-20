"""Exercise 2 · Two numbers on one line"""


def parse_two_numbers(line):
    first, second = line.split()
    return int(first), int(second)
