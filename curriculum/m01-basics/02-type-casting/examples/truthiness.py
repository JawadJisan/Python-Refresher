values = [0, 1, -1, 0.0, "", " ", "False", None, [], [0], {}, {"a": 1}]

for value in values:
    print(f"{value!r:>10} -> {bool(value)}")
