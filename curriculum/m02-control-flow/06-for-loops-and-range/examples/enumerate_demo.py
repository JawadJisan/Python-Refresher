names = ["Ada", "Grace", "Linus"]

# JS habit
for i in range(len(names)):
    print(i, names[i])

# Pythonic
for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")
