a = [1, 2, 3]
b = a                  # NOT a copy: two names, one list
b.append(4)
print(a)               # [1, 2, 3, 4]
print(a is b)          # True

c = a.copy()           # or a[:] or list(a)
c.append(5)
print(a, c)            # [1, 2, 3, 4] [1, 2, 3, 4, 5]


def add_item(items):
    items.append("surprise")     # mutates the caller's list!


shopping = ["milk"]
add_item(shopping)
print(shopping)
