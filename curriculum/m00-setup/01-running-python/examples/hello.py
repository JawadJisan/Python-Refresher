print("Hello, Python!")

# Many values in one call: separated by a space by default
print("Python", "is", "fun")

# sep = what goes between values, end = what goes at the end (default "\n")
print(2026, 12, 20, sep="-")
print("Loading", end="")
print("...", end="")
print(" done!")

# print returns None, so it is NOT the same as returning a value
result = print("I am printed")
print("print() returned:", result)
