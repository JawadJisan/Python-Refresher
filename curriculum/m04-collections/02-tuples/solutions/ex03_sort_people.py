"""Exercise 3 · Sort by age, then name"""


def sort_people(people):
    flipped = []
    for name, age in people:
        flipped.append((age, name))
    result = []
    for age, name in sorted(flipped):
        result.append((name, age))
    return result
    # After M5 (lambdas): return sorted(people, key=lambda p: (p[1], p[0]))
