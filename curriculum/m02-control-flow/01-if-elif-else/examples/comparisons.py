print(1 == 1.0)        # True  (same value, int vs float is fine)
print(1 == "1")        # False (no coercion, unlike JS ==)
print("a" < "b" < "c") # True  (chained, and strings compare alphabetically)

x = None
if x is None:          # the one place `is` belongs
    print("no value yet")

age = 17
if age >= 18:
    print("adult")
else:
    pass               # an empty block needs pass
print("done")
