---
title: Lists
summary: JS arrays with different method names, plus the aliasing gotcha (`b = a` is not a copy) that bites in both languages.
runtime: browser
originals: [basics__list.py, mosh__list.py]
requires: [control-flow/for-loops-and-range, strings/indexing-and-slicing]
---

## The idea

A **list** is an ordered, mutable sequence: `nums = [5, 10, 15]`. Indexing and slicing work exactly like strings (M3): `nums[-1]`, `nums[1:3]`, `nums[::-1]`.

| Method | Does | Returns |
|---|---|---|
| `a.append(x)` | add one item to the end | `None` |
| `a.extend(other)` / `a += other` | add many items | `None` |
| `a.insert(i, x)` | insert before index `i` | `None` |
| `a.pop()` / `a.pop(i)` | remove and **return** the last item, or the one at `i` | the item |
| `a.remove(x)` | remove the **first** `x` (ValueError if missing) | `None` |
| `a.index(x)` / `a.count(x)` | position / how many | int |
| `a.sort()` / `a.reverse()` | in place | `None` |
| `a.copy()` / `a[:]` / `list(a)` | shallow copy | new list |
| `del a[i]`, `del a[1:3]` | delete by index or slice | n/a |

- Methods that **change** the list return `None`. That's Python's way of saying "I modified it in place".
- `len(a)`, `x in a`, `min(a)`, `max(a)` and `sum(a)` are built-in **functions**, not methods.
- **Assignment never copies.** `b = a` makes two names for the **same** list. Use `a.copy()` when you need a separate one.

## JS → Python

| JS | Python |
|---|---|
| `arr.length` | `len(arr)` |
| `arr.push(x)` | `arr.append(x)` |
| `arr.push(...more)` | `arr.extend(more)` |
| `arr.unshift(x)` | `arr.insert(0, x)` |
| `arr.shift()` | `arr.pop(0)` (slow on big lists; see `deque` in lesson 9) |
| `arr.splice(i, 1)` | `del arr[i]` or `arr.pop(i)` |
| `arr.includes(x)` | `x in arr` |
| `arr.indexOf(x)` | `arr.index(x)` (raises if missing!) |
| `[...arr]` | `arr.copy()` or `arr[:]` |
| `arr.concat(b)` | `arr + b` |

## Examples

[▶ examples/list_methods.py](examples/list_methods.py)

[▶ examples/aliasing.py](examples/aliasing.py)

## Common mistakes

- **`x = items.append(4)`**, then `x` is `None`. The same goes for `sort()`, `reverse()` and `extend()`.
- **Naming a list `list`**, like the old `list.py`. After that, `list("abc")` fails with `'list' object is not callable`.
- **`a.remove(x)` when `x` might be missing.** Guard it with `if x in a:` (as the original does) or use try/except.
- **`b = a` and then mutating `b`.** `a` changes too, because they're one object. The same happens when you pass a list to a function and it appends to it.
- **`number[-1:-5]` returns `[]`** (the old file says "not working"). With the default step of +1 you can't walk backwards. Use `number[-1:-5:-1]` or `number[-4:]`.

## Teach it

- `b = a; b.append(99); print(a)`. Draw two arrows pointing at one box. This is the most important diagram of the module.
- Ask "what does `append` return?", let students guess, then show `None` and explain the "mutators return None" rule.
- Revisit the original `list.py`: rename `list` to `nums`, then fix the negative slice together.
