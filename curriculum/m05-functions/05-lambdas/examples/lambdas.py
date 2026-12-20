double = lambda num: num * 2  # noqa: E731  (the old file's style; prefer def)
print(double(50), double)

users = [
    {"name": "cy", "age": 25, "score": 90},
    {"name": "ada", "age": 36, "score": 95},
    {"name": "bo", "age": 17, "score": 90},
]
print([u["name"] for u in sorted(users, key=lambda u: u["age"])])
print(max(users, key=lambda u: u["score"])["name"])

# score high->low, then name a->z
board = sorted(users, key=lambda u: (-u["score"], u["name"]))
print([(u["name"], u["score"]) for u in board])

print(list(map(lambda n: n * n, [1, 2, 3])), list(filter(lambda n: n % 2, range(6))))
print(sorted(["banana", "Apple", "cherry"], key=str.lower))   # no lambda needed
