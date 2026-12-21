---
title: Comprehensions
summary: "`map` + `filter` in one readable line: list, dict and set comprehensions, plus where the `if` goes (and where `if ... else` goes)."
runtime: browser
originals: [basics__listComprehension.py]
requires: [collections/lists, collections/dictionaries]
---

## The idea

A comprehension builds a collection from an iterable in one expression:

```python
[expression  for item in iterable  if condition]
```

| Kind | Example | Result |
|---|---|---|
| list | `[n * n for n in nums if n % 2 == 0]` | `[4, 16]` |
| dict | `{name: len(name) for name in names}` | `{"Ada": 3, ...}` |
| set | `{w[0] for w in words}` | unique first letters |
| generator | `sum(n * n for n in nums)` | lazy, with no list built |

- **Filtering** (`if` at the end) decides **which** items are kept.
- **Choosing a value** (a conditional expression at the front) decides **what** each item becomes: `[n if n > 0 else 0 for n in nums]`.
- **Nested loops** read left to right, like the equivalent `for` loops: `[(p, a) for p in players for a in ages]`.
- Without brackets inside a function call it's a **generator expression**: `sum(x for x in xs)`, `any(...)`, `",".join(...)`. It's lazy and memory-friendly.
- Readability rule: if it doesn't fit on one or two lines, or has more than one `for` plus an `if`, write a normal loop.

## JS → Python

| JS | Python |
|---|---|
| `arr.map(x => x * 2)` | `[x * 2 for x in arr]` |
| `arr.filter(x => x > 0)` | `[x for x in arr if x > 0]` |
| `arr.filter(f).map(g)` | `[g(x) for x in arr if f(x)]` |
| `arr.map(x => x > 0 ? x : 0)` | `[x if x > 0 else 0 for x in arr]` |
| `Object.fromEntries(arr.map(x => [x, f(x)]))` | `{x: f(x) for x in arr}` |
| `new Set(arr.map(f))` | `{f(x) for x in arr}` |
| `arr.flatMap(row => row)` | `[x for row in arr for x in row]` |
| `arr.reduce((s, x) => s + x * x, 0)` | `sum(x * x for x in arr)` |

## Examples

[▶ examples/comprehensions.py](examples/comprehensions.py)

## Common mistakes

- **`if/else` in the wrong place.** `[x for x in xs if x > 0 else 0]` is a SyntaxError. A filter has no else. To transform, put the conditional at the front.
- **Two `if`s instead of `and`.** The old `listComprehension.py` writes `if num % 2 == 1 if num % 5 == 0`. It's legal, but `if a and b` reads better.
- **Comprehensions for side effects:** `[print(x) for x in xs]` builds a list of `None`s. Use a `for` loop.
- **Over-nesting.** Three levels deep is unreadable. Write loops.
- **`{}` for an empty set comprehension result.** `{x for x in []}` is an empty **set**, but the literal `{}` is a dict.

## Teach it

- Translate `.map().filter()` chains from JS to Python live. Students already think in map and filter, and this is just new syntax.
- Run the original `listComprehension.py`, then refactor its nested player/age loops into one comprehension, and explain that the order is the same as the `for` loops.
- The if-at-the-end vs if-else-at-the-front distinction trips everyone up once. Show both side by side.
