"""Exercise 5 · Where is the biggest?"""


def index_of_max(numbers):
    best_index = None
    for i, n in enumerate(numbers):
        if best_index is None or n > numbers[best_index]:
            best_index = i
    return best_index
