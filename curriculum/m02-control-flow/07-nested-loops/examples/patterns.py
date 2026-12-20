n = 4
for i in range(1, n + 1):           # nested loops version
    for _ in range(i):
        print("#", end="")
    print()

for i in range(1, n + 1):           # the Pythonic way: string repetition
    print(" " * (n - i) + "#" * i)

for row in range(1, 4):             # a small multiplication grid
    for col in range(1, 4):
        print(f"{row * col:3}", end="")
    print()
