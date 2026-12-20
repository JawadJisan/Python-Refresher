import random
import secrets
from collections import Counter

print(random.randint(1, 6), random.choice(["rock", "paper", "scissors"]))

rolls = Counter(random.randint(1, 6) for _ in range(6000))
print(sorted(rolls.items()))                 # each face ~1000

cards = ["A", "K", "Q", "J"]
random.shuffle(cards)                        # in place; returns None
print(cards, random.sample(range(1, 50), 6))

rng = random.Random(42)                      # a seeded generator of our own
print([rng.randint(1, 6) for _ in range(5)])
rng = random.Random(42)
print([rng.randint(1, 6) for _ in range(5)])  # identical: same seed

print(random.choices(["cherry", "bell", "7"], weights=[6, 3, 1], k=3))
print(secrets.token_hex(8))                  # for anything security-related
