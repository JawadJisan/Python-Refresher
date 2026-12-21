---
title: def & return
summary: Functions that return values instead of printing them, multiple return values, the implicit `None`, and docstrings.
runtime: browser
originals: [basics__function.py, basics__lembda.py]
requires: [control-flow/if-elif-else]
demo: recursion
---

## The idea

```python
def area(width, height):
    """Return the area of a rectangle."""     # docstring: shows up in help(area)
    return width * height

print(area(3, 4))       # 12
```

- `def name(params):` plus an indented body. There are no braces and no `function` keyword.
- **`return` sends a value back** to the caller. **`print` only shows text** on the screen and gives nothing back. A function that prints its result can't be tested or reused.
- A function without a `return` (or with a bare `return`) returns **`None`**.
- `return a, b` returns a **tuple**, which you unpack with `x, y = f()`.
- Functions are values: you can store them in variables, put them in lists, and pass them to other functions (`sorted(key=len)`). There's no hoisting, though: a function must be **defined before it's called** at run time.
- Add **type hints** if you like (`def area(width: float, height: float) -> float:`). They document intent, and Python doesn't enforce them (M8).

## JS → Python

| JS | Python |
|---|---|
| `function area(w, h) { return w * h }` | `def area(w, h):` / `    return w * h` |
| `const area = (w, h) => w * h` | `def area(w, h): return w * h` (or a lambda, lesson 5) |
| returns `undefined` by default | returns `None` by default |
| `return [sum, product]` | `return total, product` |
| JSDoc `/** ... */` | `"""docstring"""` as the first line of the body |
| hoisting: call before `function` declaration works | `NameError`: define first, call later |

## Examples

[▶ examples/return_vs_print.py](examples/return_vs_print.py)

## Common mistakes

- **Printing instead of returning.** The old `doubleIt(num)` printed `num`. It doesn't double anything and returns `None`, so `doubleIt(5) + 1` crashes.
- **Forgetting `return`** in one branch. `if x > 0: return "pos"` with no `else` returns `None` for negatives.
- **Calling before defining** at module level gives `NameError`. Order matters in scripts.
- **`total = add` (no parentheses)** stores the function. You need `add(1, 2)` to call it.
- **Code after `return`** never runs.

## Teach it

- Show `doubleIt` from the original file, then ask the class: "what is `doubleIt(5) + 1`?" Run it and fix it together with `return num * 2`.
- Rule for the course: functions **return**, and only `main()` prints. That's exactly why every exercise here is testable.
- Return two values from one function and unpack them. JS developers usually reach for an array or an object here.
