age = 45
rate = 2.5
name = "Ada"
is_admin = False
nickname = None

print(age, rate, name, is_admin, nickname)
print(type(age), type(rate), type(name), type(is_admin), type(nickname))

# int and float are different types; ints never overflow
print(10 / 2)        # 5.0  (division always gives a float)
print(2 ** 100)      # a 31-digit int, no BigInt needed

# multiple assignment and the swap trick
x, y = 1, 2
x, y = y, x
print("x =", x, "y =", y)

# isinstance is how you check a type in real code
print(isinstance(age, int), isinstance(rate, int))
