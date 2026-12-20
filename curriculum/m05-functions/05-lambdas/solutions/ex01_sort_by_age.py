"""Exercise 1 · Sort records"""


def by_age(people):
    return sorted(people, key=lambda person: person["age"])
