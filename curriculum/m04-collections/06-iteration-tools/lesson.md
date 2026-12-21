---
title: zip, sorted & friends
summary: "`enumerate`, `zip`, `sorted(key=...)`, `reversed`, `min`/`max` with a key, and `any`/`all`: the built-ins that replace most index loops."
runtime: browser
originals: [basics__dictionary.py]
requires: [collections/lists, collections/tuples]
---

## The idea

These built-ins work on **any iterable**: lists, tuples, strings, dict views, ranges and files.

| Built-in | Gives you |
|---|---|
| `enumerate(xs, start=0)` | `(index, item)` pairs |
| `zip(a, b, ...)` | tuples taking one item from each, stopping at the **shortest** (`strict=True` raises instead) |
| `sorted(xs, key=..., reverse=...)` | a **new** sorted list; works on anything |
| `reversed(xs)` | a reverse iterator (no copy) |
| `min(xs, key=...)`, `max(xs, key=...)` | the smallest or largest item, by key |
| `sum(xs)`, `any(xs)`, `all(xs)` | total / at least one truthy / all truthy |

- **`key=`** takes a **function** that maps each item to the value to compare by: `key=len`, `key=str.lower`, `key=scores.get`. Lambdas (`key=lambda p: p["age"]`) come in M5.
- `sorted` is **stable**: items with equal keys keep their original order. To sort by A, then B, you can sort by B first and then by A, or use a tuple key.
- `list.sort()` sorts in place and returns `None`. `sorted()` returns a new list and leaves the original alone.
- `dict(zip(keys, values))` builds a dict from two parallel lists.
- Many of these return **iterators** (zip, enumerate, reversed). Wrap them in `list()` to print or reuse them, because an iterator can be consumed only once.

## JS → Python

| JS | Python |
|---|---|
| `arr.forEach((x, i) => ...)` | `for i, x in enumerate(arr):` |
| `a.map((x, i) => [x, b[i]])` | `zip(a, b)` |
| `Object.fromEntries(keys.map((k, i) => [k, vals[i]]))` | `dict(zip(keys, vals))` |
| `[...arr].sort((a, b) => a.length - b.length)` | `sorted(arr, key=len)` |
| `arr.toSorted()` | `sorted(arr)` |
| `[...arr].reverse()` | `list(reversed(arr))` or `arr[::-1]` |
| `arr.some(f)` / `arr.every(f)` | `any(...)` / `all(...)` |
| `Math.max(...arr.map(f))` | `max(arr, key=f)` returns the **item**, not the key |

## Examples

[▶ examples/tools.py](examples/tools.py)

## Common mistakes

- **`sorted(words)` puts "Zebra" before "apple"**, because uppercase sorts first. Use `key=str.lower`.
- **Reusing a `zip` or `enumerate` object.** The second loop sees nothing, because the iterator is already exhausted.
- **`zip` silently drops extra items** when the lengths differ. Use `zip(a, b, strict=True)` if they must match.
- **`max(d)` on a dict** compares the **keys**. For the key with the highest value: `max(d, key=d.get)`.
- **`key=len()`** (calling it) instead of `key=len` (passing the function).

## Teach it

- Rewrite three JS-style index loops (`for i in range(len(...))`) with `enumerate` and `zip`. Count the brackets you deleted.
- Sort a list of words three ways: the default, by length, then case-insensitive. Show stability by sorting by length after an alphabetical sort.
- `max(scores, key=scores.get)` answers "who won?" in one line. Students love it.
