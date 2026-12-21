---
title: The random module
summary: Dice, shuffles and picks. Plus how to make randomness testable by seeding it or passing in your own `random.Random`.
runtime: browser
requires: [functions/def-and-return, collections/lists]
---

## The idea

```python
import random

random.randint(1, 6)          # 1..6 INCLUSIVE (unlike range)
random.random()               # float in [0.0, 1.0)
random.uniform(1.5, 2.5)      # float in a range
random.choice(["rock", "paper", "scissors"])
random.choices(symbols, weights=[5, 3, 1], k=3)   # with replacement, weighted
random.sample(deck, 5)        # without replacement
random.shuffle(cards)         # IN PLACE, returns None
```

- **Seeding** makes the sequence repeatable: `random.seed(42)`. The same seed always produces the same rolls.
- For testable code, **don't call the global `random` functions deep inside your logic.** Accept an `rng` parameter that defaults to the module, `def roll(rng=random):`. Tests can then pass `random.Random(42)`, which is its own seeded generator, or a fake with fixed answers.
- The `random` module is **not for security** (passwords, tokens, keys). Use `secrets.token_hex()` and `secrets.choice()` for those.

## JS → Python

| JS | Python |
|---|---|
| `Math.random()` | `random.random()` |
| `Math.floor(Math.random() * 6) + 1` | `random.randint(1, 6)` |
| `arr[Math.floor(Math.random() * arr.length)]` | `random.choice(arr)` |
| Fisher–Yates by hand | `random.shuffle(arr)` |
| `crypto.randomUUID()` / `crypto.getRandomValues` | `uuid.uuid4()` / `secrets` |
| no built-in seeding | `random.seed(42)` or `random.Random(42)` |

## Examples

[▶ examples/randomness.py](examples/randomness.py)

## Common mistakes

- **`cards = random.shuffle(cards)`** sets cards to `None`. `shuffle` works in place.
- **Treating `randint(1, 6)` as exclusive.** Unlike `range`, it includes both ends.
- **Random calls buried in logic** make tests flaky. Inject `rng` or the chosen values.
- **`random` for passwords or tokens.** It's predictable. Use `secrets`.
- **Re-seeding inside a loop** with the same seed repeats the same "random" value every time.

## Teach it

- Roll 6000 dice with `Counter(random.randint(1, 6) for _ in range(6000))`. Each face comes up roughly 1000 times, which makes "uniform" concrete.
- Seed it live: every student who runs `random.seed(7); random.randint(1, 100)` gets the same number. That's how tests make randomness deterministic.
- Pass `rng=random.Random(0)` into a game function. It's the dependency-injection idea JS developers know from mocking `Math.random`.
