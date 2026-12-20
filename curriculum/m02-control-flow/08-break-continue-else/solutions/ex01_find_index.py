"""Exercise 1 · Find with for/else"""


def find_index(items, target):
    for i, item in enumerate(items):
        if item == target:
            index = i
            break
    else:
        index = -1
    return index
