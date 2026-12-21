---
title: Lambdas & key functions
summary: One-expression anonymous functions, and where they shine. `sorted(key=...)`, `max(key=...)`, `map` and `filter`, and when a named `def` is better.
runtime: browser
originals: [basics__lembda.py]
requires: [functions/def-and-return, collections/lists]
---

## The idea

```python
double = lambda num: num * 2          # same as: def double(num): return num * 2
sorted(users, key=lambda u: u["age"])
```

- `lambda params: expression` creates a small function. It's limited to **one expression**: no statements, no `return`, and no assignments (`:=` aside).
- Lambdas are useful **inline**, wherever a function is expected:
  - sort and pick: `sorted(xs, key=...)`, `max(xs, key=...)`, `min(...)`, `list.sort(key=...)`
  - transform: `map(f, xs)`, `filter(pred, xs)` (though comprehensions are usually clearer)
  - callbacks: GUI buttons (PyQt module), `defaultdict(lambda: "n/a")`
- **Tuple keys** sort by several fields: `key=lambda p: (-p["score"], p["name"])` sorts by score descending, then name ascending.
- Assigning a lambda to a name (`double = lambda ...`) works, but style guides (and ruff E731) prefer `def`, which gets a real name in tracebacks and can have a docstring.
- Often you don't need a lambda at all. `key=len`, `key=str.lower` and `key=d.get` already are functions. `operator.itemgetter("age")` and `attrgetter("name")` are ready-made key functions.

## JS → Python

| JS | Python |
|---|---|
| `x => x * 2` | `lambda x: x * 2` |
| `(a, b) => a + b` | `lambda a, b: a + b` |
| `arr.sort((a, b) => a.age - b.age)` | `arr.sort(key=lambda u: u["age"])` (a key, not a comparator) |
| `arr.map(f)` | `[f(x) for x in arr]` or `list(map(f, arr))` |
| `arr.filter(p)` | `[x for x in arr if p(x)]` or `list(filter(p, arr))` |
| multi-line arrow functions `x => { ... }` | not possible; write a `def` |

## Examples

[▶ examples/lambdas.py](examples/lambdas.py)

## Common mistakes

- **Writing a JS-style comparator** (`key=lambda a, b: a - b`) gives a TypeError. Python's `key` takes **one** item and returns what to compare. Use `functools.cmp_to_key` if you really need a comparator.
- **Calling the function you pass:** `key=len()` instead of `key=len`.
- **`map` returns an iterator.** Printing it shows `<map object>`, so wrap it in `list()`.
- **Overstuffed lambdas** with nested ternaries. If it needs explaining, make it a named `def`.

## Teach it

- Translate three JS `.sort((a, b) => ...)` calls into key functions. The mental switch from "compare two" to "rank one" is the whole lesson.
- Sort a leaderboard by score descending, then name ascending, with a tuple key. Ask why `-score` works for numbers but not for strings.
- Show the original `basics__lembda.py`. Then show that `double = lambda ...` is just a function with a worse name: `print(double)` shows `<function <lambda>>`.
