def double_it_badly(num):       # like the old doubleIt
    print(num * 2)              # shows it... and returns None


def double_it(num):
    """Return num doubled."""
    return num * 2


result = double_it_badly(5)
print("result:", result)        # result: None
print(double_it(5) + 1)         # 11


def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


low, high, avg = stats([4, 8, 15])
print(low, high, round(avg, 2))
help(double_it)
