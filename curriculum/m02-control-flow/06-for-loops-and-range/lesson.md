---
title: for loops & range
summary: "`for` is always for-each. `range()` replaces `for (let i = 0; ...)`, and `enumerate()` gives you the index too."
runtime: browser
originals: [basics__forLoop.py]
requires: [control-flow/if-elif-else]
demo: for
---

## The idea

Python's `for` walks over **anything iterable**: lists, strings, ranges, dict keys, file lines and so on. There's no C-style `for (;;)`.

```python
for fruit in ["apple", "kiwi"]:
    print(fruit)

for ch in "hey":          # strings are iterable too
    print(ch)
```

When you need numbers, use **`range(start, stop, step)`**. **`stop` is excluded**, like `slice` in JS:

| Call | Produces |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

Need the index **and** the item? Use **`enumerate`**, not `range(len(...))`:

```python
for i, name in enumerate(["Ada", "Linus"], start=1):
    print(i, name)          # 1 Ada / 2 Linus
```

- `range` is lazy: `range(1_000_000)` doesn't build a million-item list.
- The loop variable keeps its last value after the loop (there's no block scope in Python).
- Changing the loop variable inside the body doesn't skip iterations. The next item just overwrites it.

## JS → Python

| JS | Python |
|---|---|
| `for (let i = 0; i < 5; i++)` | `for i in range(5):` |
| `for (let i = 10; i > 0; i -= 2)` | `for i in range(10, 0, -2):` |
| `for (const x of arr)` | `for x in arr:` |
| `arr.forEach((x, i) => ...)` | `for i, x in enumerate(arr):` |
| `for (const k in obj)` | `for k in d:` (keys) |
| `Array.from({length: 3}, (_, i) => i)` | `list(range(3))` |

## Examples

[▶ examples/for_basics.py](examples/for_basics.py)

[▶ examples/enumerate_demo.py](examples/enumerate_demo.py)

## Common mistakes

- **Off-by-one with `range`.** `range(1, 10)` stops at 9. For 1..10 inclusive, write `range(1, 11)`.
- **`for i in range(len(items)): items[i]`.** It works, but it's the JS habit. Use `for item in items` or `enumerate`.
- **Shadowing built-ins.** The old `forLoop.py` names its total `sum`, so the `sum()` function is gone for the rest of the file. Call it `total`.
- **Modifying a list while looping over it** (removing items). You'll skip elements. Loop over a copy (`for x in items[:]`) or build a new list.
- **Expecting `range` to print a list.** `print(range(3))` shows `range(0, 3)`. Wrap it in `list()` to see the values.

## Teach it

- Write the same loop three ways on the board: C-style JS, `for...of`, and Python. Python only has the second kind.
- Quiz `range(1, 10, 2)` and `range(10, 0, -3)` aloud before running them.
- Refactor `range(len(...))` code into `enumerate` together. It's the most common review comment JS developers get in Python code.
