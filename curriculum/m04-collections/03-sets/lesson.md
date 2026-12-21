---
title: Sets
summary: Unique items with O(1) membership tests and real set algebra (`&`, `|`, `-`, `^`) that JS `Set` only recently got.
runtime: browser
originals: [basics__set.py]
requires: [collections/lists]
---

## The idea

A **set** is an unordered collection of **unique, hashable** items: `tags = {"py", "ai"}`.

- `set(items)` removes duplicates instantly. Note that `{}` is an empty **dict**, so an empty set is `set()`.
- `x in s` is **O(1)** (a hash lookup), versus O(n) for a list. If you check membership in a loop, build a set first.
- Add and remove with `s.add(x)`, `s.discard(x)` (no error if missing), `s.remove(x)` (KeyError if missing) and `s.update(many)`.
- **Set algebra** with operators:

| Operator | Method | Meaning |
|---|---|---|
| `a \| b` | `a.union(b)` | in either |
| `a & b` | `a.intersection(b)` | in both |
| `a - b` | `a.difference(b)` | in a, not b |
| `a ^ b` | `a.symmetric_difference(b)` | in exactly one |
| `a <= b` | `a.issubset(b)` | every item of a is in b |

- **No order and no indexing:** `s[0]` is a TypeError. If you need order, `sorted(s)` gives a list.
- `frozenset` is the immutable version, so it can go inside other sets or be a dict key.

## JS → Python

| JS | Python |
|---|---|
| `new Set(arr)` | `set(arr)` |
| `[...new Set(arr)]` | `list(set(arr))` (order lost) or `list(dict.fromkeys(arr))` (order kept) |
| `s.has(x)` | `x in s` |
| `s.add(x)` / `s.delete(x)` | `s.add(x)` / `s.discard(x)` |
| `s.size` | `len(s)` |
| `a.intersection(b)` (ES2025) | `a & b` |
| `new Set()` | `set()` (not `{}`!) |

## Examples

[▶ examples/sets.py](examples/sets.py)

## Common mistakes

- **`empty = {}`** creates a dict. Use `set()`.
- **Expecting order.** `print({3, 1, 2})` may look sorted for small ints, but that's luck. Never rely on it, and use `sorted()`.
- **Putting lists in a set** gives `TypeError: unhashable type: 'list'`. Use tuples.
- **`set(items)` to dedupe when order matters.** Use `dict.fromkeys(items)` (dicts keep insertion order) or a `seen` set in a loop.
- **`s.remove(x)` on a missing item** raises KeyError. `discard` is the forgiving version.

## Teach it

- Two friend lists, then ask "who's in both?" `&` reads like the Venn diagram. Draw it.
- Time it: `x in big_list` vs `x in big_set` for a million items. It's a powerful lesson in data structures.
- `{}` vs `set()`: a quick trick question that everyone gets wrong once.
