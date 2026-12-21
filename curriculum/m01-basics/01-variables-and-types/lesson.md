---
title: Variables & types
summary: No let/const/var, snake_case everywhere, and one `None` instead of null + undefined.
runtime: browser
originals: [basics__variable.py, basics__main.py]
requires: [setup/running-python]
---

## The idea

A variable is just a **name bound to an object**. There's no declaration keyword. The first assignment creates the name:

```python
age = 45            # int   (whole numbers, unlimited size)
rate = 2.5          # float (64-bit, like JS number)
name = "Ada"        # str   (immutable text)
is_admin = False    # bool  (True / False, capitalized!)
nickname = None     # NoneType: "no value"
```

- Types belong to **values**, not names. `x = 1` and then `x = "one"` is legal (but don't).
- `type(x)` tells you the type. `isinstance(x, int)` checks it.
- Python's convention is **snake_case** for variables and functions, and **UPPER_CASE** for "constants". Nothing enforces constants; they're a promise to other developers.
- `int` and `float` are separate types. `10 / 2` gives the float `5.0`, and integers never overflow: `2 ** 100` works.
- You can assign several names at once: `x, y = 1, 2`. Swapping is `x, y = y, x`.

## JS → Python

| JS | Python |
|---|---|
| `let count = 0` | `count = 0` |
| `const MAX = 10` | `MAX = 10` (by convention only) |
| `let userName` | `user_name = None` (must assign something) |
| `null`, `undefined` | `None` |
| `true` / `false` | `True` / `False` |
| `typeof x` → `"number"` | `type(x)` → `<class 'int'>` |
| `number` (one type) | `int` and `float` |
| `BigInt` | not needed: `int` is unbounded |
| `[a, b] = [b, a]` | `a, b = b, a` |

## Examples

[▶ examples/variables.py](examples/variables.py)

Names point at objects. Two names can point at the same object:

[▶ examples/names_and_objects.py](examples/names_and_objects.py)

## Common mistakes

- **camelCase names** (`isSingle`, `firstName`, as in your old `variable.py`). They work, but every Python linter and code reviewer will flag them. Use `is_single`, `first_name`.
- **`true` / `null`** → `NameError`. They're `True` and `None`.
- **Expecting `const`.** `MAX = 10` can be reassigned. Use `typing.Final` if you want a type checker to warn you.
- **Using a name before assigning it.** `print(total)` before `total = 0` raises `NameError`. There's no hoisting.
- **Naming variables after built-ins** (`list`, `str`, `sum`, `input`), which hides the built-in for the rest of the file.

## Teach it

- Draw the "sticky note on a box" model: a name is a sticky note, the object is the box. `b = a` sticks a second note on the same box. That model pays off later with lists and mutability.
- Ask the JS developers in the room: "What's the Python for `undefined`?" Then show that a missing *variable* is an error, not a value.
- Do a quick rename drill on camelCase code from a JS project, and have students convert it to snake_case.
