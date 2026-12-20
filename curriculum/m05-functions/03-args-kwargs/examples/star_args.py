def all_sum(num1, num2, *numbers):     # like the old allSum
    print("extra:", numbers)
    return num1 + num2 + sum(numbers)


print(all_sum(45, 45, 50))


def famous_name(first, last, **additional):
    for key, value in additional.items():
        print(f"  {key}: {value}")
    return f"{first} {last}"


print(famous_name("Ada", "Lovelace", title="Countess", born=1815))

nums = [3, 1, 2]
print(max(*nums), max(nums))           # both work: max accepts either
settings = {"sep": " | ", "end": "!\n"}
print("a", "b", "c", **settings)


def logged(func):
    def wrapper(*args, **kwargs):      # pass-through: accept anything...
        print(f"calling {func.__name__}{args} {kwargs}")
        return func(*args, **kwargs)   # ...and forward it untouched
    return wrapper


print(logged(pow)(2, 10))
