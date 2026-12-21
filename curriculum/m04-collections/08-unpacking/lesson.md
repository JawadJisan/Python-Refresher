---
title: Unpacking
summary: Destructuring without braces. `a, b = b, a`, starred `first, *rest`, and `*`/`**` to spread into lists, calls and dicts.
runtime: browser
originals: [basics__tuples.py]
requires: [collections/tuples]
---

## The idea

Any iterable can be **unpacked** into names, as long as the counts match:

```python
x, y = (3, 4)
name, age, city = "Ada,36,London".split(",")
a, b = b, a                    # swap: the right side is built first
for key, value in d.items():   # unpacking in a loop
```

- **Starred target**: one name can soak up "the rest" as a **list**:
  `first, *middle, last = [1, 2, 3, 4]` → `1`, `[2, 3]`, `4`. `head, *tail = items` works too.
- `_` is the convention for "I don't need this one": `_, ext = "photo.jpg".rsplit(".", 1)`.
- Nested patterns work: `for i, (name, score) in enumerate(pairs):`.
- **Spreading** with `*` and `**`:
  - `[*a, *b]` and `(*a, x)` spread into list and tuple literals.
  - `{**defaults, **overrides}` spreads into a dict (right wins).
  - `print(*items)` passes each item as a separate argument. `f(**options)` passes dict keys as keyword arguments (M5).
  - `zip(*grid)` spreads the rows into zip, which transposes them (you saw this in 2D collections).

## JS → Python

| JS | Python |
|---|---|
| `const [x, y] = pt` | `x, y = pt` |
| `[a, b] = [b, a]` | `a, b = b, a` |
| `const [first, ...rest] = arr` | `first, *rest = arr` |
| (no JS equivalent) | `first, *mid, last = arr` |
| `[...a, ...b]` | `[*a, *b]` |
| `{...a, ...b}` | `{**a, **b}` |
| `fn(...args)` | `fn(*args)` |
| `const { name, age } = obj` | `name, age = d["name"], d["age"]` (no dict destructuring) |

## Examples

[▶ examples/unpacking.py](examples/unpacking.py)

## Common mistakes

- **Count mismatch:** `a, b = [1, 2, 3]` gives `ValueError: too many values to unpack (expected 2)`. Use a starred name, or check the data.
- **Expecting a tuple from a starred target.** `*rest` is always a **list**, even when it's empty.
- **Two starred names** (`*a, *b = items`) is a SyntaxError. Only one is allowed.
- **Dict destructuring JS-style:** `{name, age} = person` doesn't exist. And unpacking a dict directly (`a, b = d`) gives you its **keys**.

## Teach it

- Swap without a temp variable: `a, b = b, a`. Explain that the right side becomes a tuple first.
- `first, *middle, last` is the "Python has it, JS doesn't" moment. Use it on a list of race finishers.
- Parse CSV-ish lines with `name, age, city = line.split(",")`, then break it with a 4-field line to show the ValueError.
