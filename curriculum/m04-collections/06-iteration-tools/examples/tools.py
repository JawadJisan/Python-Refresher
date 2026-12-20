names = ["ada", "Bo", "cyrus", "Di"]
scores = [90, 72, 85, 90]

for i, name in enumerate(names, start=1):
    print(i, name)

for name, score in zip(names, scores):
    print(f"{name:>6}: {score}")

board = dict(zip(names, scores))
print(board, max(board, key=board.get))

print(sorted(names))                    # uppercase first!
print(sorted(names, key=str.lower))
print(sorted(names, key=len))           # stable: ties keep their order
print(list(reversed(names)), any(s > 89 for s in scores), all(s > 70 for s in scores))

pairs = zip(names, scores)
print(list(pairs), list(pairs))         # an iterator is consumed once
