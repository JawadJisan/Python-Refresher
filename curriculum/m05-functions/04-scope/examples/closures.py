def make_counter():
    count = 0                     # enclosing scope

    def increment():
        nonlocal count            # rebind the enclosing variable
        count += 1
        return count

    return increment


click = make_counter()
click()
click()
print(click())                    # 3: the state lives in the closure

other = make_counter()
print(other())                    # 1: each call makes a new closure

late = [lambda: i for i in range(3)]  # noqa: B023  (ruff warns about this too)
bound = [lambda i=i: i for i in range(3)]
print([f() for f in late], [f() for f in bound])
