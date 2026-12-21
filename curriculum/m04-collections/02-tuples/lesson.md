---
title: Tuples
summary: Immutable, fixed-size records. They return several values from a function, compare element by element, and can be dict keys.
runtime: browser
originals: [basics__tuples.py]
requires: [collections/lists]
---

## The idea

A **tuple** is an ordered, **immutable** sequence: `point = (3, 4)`.

- The **comma** makes the tuple, not the parentheses: `things = "pen", "ink"` is a tuple, and so is `(5,)`. But `(5)` is just the int 5.
- `return a, b` returns **one tuple**, and `x, y = f()` unpacks it (more in lesson 8).
- You can index and slice a tuple, and use `len`, `in`, `count` and `index`. You can't `append`, change items or delete items.
- Tuples **compare element by element**: `(1, "b") < (1, "c") < (2, "a")`. That makes "sort by age, then by name" trivial.
- Because they're immutable (and hashable when their items are), tuples can be **dict keys and set items**, for example coordinates `(x, y)`.
- Immutability is shallow: a tuple containing a list can't swap the list for another object, but the list itself can still change.

Rule of thumb: use a **list** for many items of the same kind that can grow, and a **tuple** for a small fixed record where position has meaning, like `(name, age)` or `(lat, lon)`.

## JS → Python

| JS | Python |
|---|---|
| `return [a, b]` (array as a pair) | `return a, b` (tuple) |
| `const [x, y] = point` | `x, y = point` |
| `Object.freeze([1, 2])` | `(1, 2)` |
| `JSON.stringify([x, y])` as a Map key | `(x, y)` directly as a dict key |
| no tuple type (TS: `[string, number]`) | `tuple[str, int]` in type hints |

## Examples

[▶ examples/tuples.py](examples/tuples.py)

## Common mistakes

- **A one-item tuple without the comma.** `("pen")` is a str and `("pen",)` is a tuple.
- **Trying to assign** `t[0] = 1`: `TypeError: 'tuple' object does not support item assignment`.
- **Thinking a tuple's contents are frozen.** `mega = ([2, 3], [5, 6])` still lets you do `mega[0][0] = 123`, as the old `tuples.py` shows.
- **Using a list as a dict key** gives `TypeError: unhashable type: 'list'`. Convert it with `tuple(lst)`.

## Teach it

- Run the original `tuples.py` and ask why `mega[0][0] = 123` worked when "tuples are immutable".
- Sorting people by `(age, name)` tuples shows element-wise comparison without any lambda.
- Ask what type `x = 1, 2` is. Most JS developers expect an error.
