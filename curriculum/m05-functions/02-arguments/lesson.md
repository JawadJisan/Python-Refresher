---
title: Default & keyword arguments
summary: Call with names instead of positions, give parameters defaults, force keyword-only arguments with `*`, and avoid the mutable-default trap.
runtime: browser
originals: [basics__function.py]
requires: [functions/def-and-return, collections/lists]
---

## The idea

```python
def greet(name, greeting="Hello", *, shout=False):
    text = f"{greeting}, {name}!"
    return text.upper() if shout else text

greet("Ada")                          # positional
greet("Ada", "Hi")                    # override the default
greet(greeting="Yo", name="Ada")      # keyword arguments: any order
greet("Ada", shout=True)              # after *, it can ONLY be passed by name
```

- **Default values** make a parameter optional. Parameters with defaults must come **after** those without.
- **Keyword arguments** (`name=value` at the call site) make calls self-documenting, and order no longer matters. Positional arguments come first, then keyword arguments.
- A bare **`*`** in the parameter list means everything after it is **keyword-only**. That's perfect for boolean flags: `save(data, overwrite=True)` reads better than `save(data, True)`.
- (`/` does the opposite: parameters before it are positional-only. You'll see it in `help(len)`.)
- **Defaults are evaluated once, when `def` runs**, not on every call. A mutable default (`[]`, `{}`) is **shared between calls**. Use `None` and create the value inside the function.

## JS → Python

| JS | Python |
|---|---|
| `function greet(name, greeting = "Hello")` | `def greet(name, greeting="Hello"):` |
| `greet({ name: "Ada", shout: true })` (options object) | `greet("Ada", shout=True)`: real keyword arguments |
| `function f({ shout = false } = {})` | `def f(*, shout=False):` |
| defaults evaluated on every call | defaults evaluated **once** at definition |
| missing argument → `undefined` | missing argument → `TypeError: missing 1 required positional argument` |
| extra argument → silently ignored | extra argument → `TypeError` |

## Examples

[▶ examples/arguments.py](examples/arguments.py)

[▶ examples/mutable_default.py](examples/mutable_default.py)

## Common mistakes

- **`def add_item(item, items=[])`.** The same list is reused across calls, so items pile up. Write `items=None`, then `if items is None: items = []`.
- **A non-default parameter after a default one** (`def f(a=1, b):`) is a SyntaxError.
- **A positional argument after a keyword argument** (`f(name="Ada", "Hi")`) is a SyntaxError.
- **Passing a flag positionally**, e.g. `export(data, True, False)`. Nobody can read that. Make flags keyword-only with `*`.
- **Defaults that read the clock:** `def log(msg, when=datetime.now())` records the time the module was imported.

## Teach it

- In the old `famousName(first, last, title, additional)`, `additional` is required but never used. Ask the class to make it optional with a default.
- Call the same function three ways (positional, keyword, mixed) and ask which one they'd want to read in a code review.
- Live demo of the mutable default: call `add_item("a")` twice, and watch the second call return `['a', 'a']`. It's the #1 Python interview gotcha.
