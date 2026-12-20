def min_max(nums):
    return min(nums), max(nums)        # one tuple


low, high = min_max([4, 1, 9])
print(low, high, type(min_max([1])))

things = "pen", "ink"                  # the comma makes the tuple
print(type(things), type(("pen")), type(("pen",)))

print((1, "b") < (1, "c") < (2, "a"))  # element-by-element comparison
people = [(36, "Ada"), (25, "Bo"), (36, "Al")]
print(sorted(people))                  # by age, then by name

visits = {(0, 0): "home", (2, 3): "shop"}   # tuples as dict keys
print(visits[(2, 3)])

mega = ([2, 3, 5], [5, 6, 9])
mega[0][0] = 123                       # the LIST inside can change
print(mega)
