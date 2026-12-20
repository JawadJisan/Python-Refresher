numbers = [5, 10, 15, 20]
total = 0                       # not `sum`: that would shadow the built-in
for n in numbers:
    total += n
print(total, sum(numbers))      # 50 50

print(list(range(5)))           # [0, 1, 2, 3, 4]
print(list(range(1, 10, 2)))    # [1, 3, 5, 7, 9]
print(list(range(5, 0, -1)))    # [5, 4, 3, 2, 1]

for ch in "Py":
    print(ch)
print("loop variable after the loop:", ch)
