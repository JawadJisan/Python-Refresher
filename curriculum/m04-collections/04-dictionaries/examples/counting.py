words = "the cat and the hat and the bat".split()

counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)

by_letter = {}
for w in words:
    by_letter.setdefault(w[0], []).append(w)
print(by_letter)
