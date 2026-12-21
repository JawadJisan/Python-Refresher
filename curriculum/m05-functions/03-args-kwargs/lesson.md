---
title: "*args & **kwargs"
summary: Functions that take any number of positional or keyword arguments, and spreading lists and dicts back into a call.
runtime: browser
originals: [basics__function.py]
requires: [functions/arguments, collections/tuples, collections/dictionaries]
---

## The idea

```python
def total(*numbers):              # numbers is a TUPLE of all positional args
    return sum(numbers)

def profile(name, **details):     # details is a DICT of all extra keyword args
    return {"name": name, **details}

total(1, 2, 3)                    # 6
profile("Ada", role="admin", lang="py")
```

- **`*args`** collects any extra positional arguments into a **tuple**. **`**kwargs`** collects any extra keyword arguments into a **dict**. The names `args` and `kwargs` are only a convention; the stars do the work.
- The full order of a signature: `def f(a, b=2, *args, c, d=4, **kwargs)`. That's regular params, then `*args`, then keyword-only params, then `**kwargs`.
- At the **call site**, the stars spread: `total(*[1, 2, 3])` and `profile("Ada", **{"role": "admin"})`.
- A common pattern is **pass-through**. A wrapper accepts `*args, **kwargs` and forwards them untouched: `return inner(*args, **kwargs)`. Decorators (M8) are built on this.
- Use them when the number of inputs really varies (like `print`, `max`, or logging). Don't use them to avoid writing clear parameter names.

## JS → Python

| JS | Python |
|---|---|
| `function total(...nums)` | `def total(*nums):` (a tuple) |
| `function f(opts) { opts.role }` | `def f(**opts): opts["role"]` |
| `fn(...arr)` | `fn(*arr)` |
| `fn({ ...options })` | `fn(**options)` |
| `arguments` object | none; use `*args` |
| `(...args) => inner(...args)` | `lambda *a, **kw: inner(*a, **kw)` |

## Examples

[▶ examples/star_args.py](examples/star_args.py)

## Common mistakes

- **Expecting a list.** `*args` is a **tuple**, so you can't `.append` to it.
- **Forgetting the star at the call:** `total([1, 2, 3])` passes **one** argument (a list). You want `total(*[1, 2, 3])`.
- **Reading `kwargs["x"]`** when the caller might not pass it raises KeyError. Use `kwargs.get("x", default)`.
- **Keyword arguments that collide.** `f(name="x", **{"name": "y"})` is `TypeError: got multiple values for keyword argument 'name'`.
- **Hiding a real API behind `**kwargs`.** Typos like `colour=` are silently accepted. Prefer explicit keyword-only parameters when you know the options.

## Teach it

- The original `allSum(num1, num2, *numbers)` drops the first two numbers. Call `allSum(45, 45, 50)` and ask why it returns `(50,)`.
- Build `my_print(*values, sep=" ")` to show how `print` itself works.
- Spread a config dict into a function call, `connect(**settings)`. It's the Python version of passing an options object.
