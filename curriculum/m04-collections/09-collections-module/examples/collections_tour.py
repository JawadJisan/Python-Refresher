from collections import Counter, defaultdict, deque, namedtuple

words = "the cat and the hat and the bat".split()
counts = Counter(words)
print(counts.most_common(2), counts["dog"])        # missing -> 0

groups = defaultdict(list)
for w in words:
    groups[len(w)].append(w)
print(dict(groups))

recent = deque(maxlen=3)
for page in ["/", "/learn", "/pitfalls", "/playground"]:
    recent.append(page)
print(list(recent))                                 # the oldest fell off

queue = deque(["a", "b"])
queue.appendleft("first")
print(queue.popleft(), queue)

Point = namedtuple("Point", "x y")
p = Point(3, 4)
print(p.x, p[1], p)
