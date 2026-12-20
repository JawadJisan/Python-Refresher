a, b = 1, 2
a, b = b, a
print(a, b)                                  # 2 1

first, *middle, last = ["gold", "silver", "bronze", "4th", "5th"]
print(first, middle, last)

head, *tail = [42]
print(head, tail)                            # 42 []  (rest is always a list)

name, age, city = "Ada,36,London".split(",")
_, ext = "photo.final.jpg".rsplit(".", 1)
print(name, int(age), city, ext)

for i, (who, score) in enumerate([("ada", 90), ("bo", 72)], start=1):
    print(i, who, score)

defaults = {"theme": "light", "font": 14}
print({**defaults, "font": 18})
print([*"ab", *range(3)])
print(*["no", "brackets"], sep=" | ")
