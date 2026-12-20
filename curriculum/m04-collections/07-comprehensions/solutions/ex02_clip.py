"""Exercise 2 · Clip negatives"""


def clip(nums):
    return [n if n > 0 else 0 for n in nums]
