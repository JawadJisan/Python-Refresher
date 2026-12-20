numbers = [5, 10, 55, 0, 5, 9, 20, 12, 12]
unique = set(numbers)
print(len(numbers), len(unique), sorted(unique))

a = {1, 3, 5}
b = {1, 2, 3, 4, 5}
print(a & b, a | b, b - a, a ^ {5, 6}, a <= b)

seen = set()
seen.add("py")
seen.discard("nope")          # no error
print("py" in seen, type({}), type(set()))

# Dedupe but keep the original order
print(list(dict.fromkeys(["b", "a", "b", "c", "a"])))
