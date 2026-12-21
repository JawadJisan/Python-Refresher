---
title: Type casting
summary: Python never coerces behind your back, so convert explicitly with int(), float(), str() and bool().
runtime: browser
originals: [mosh__typeConversion.py]
requires: [basics/variables-and-types]
---

## The idea

JS converts types for you (`"5" * 2 === 10`, `"5" + 2 === "52"`). Python **refuses**: mixing incompatible types raises a `TypeError`. You convert explicitly by calling the type like a function:

```python
int("42")      # 42
float("3.5")   # 3.5
str(99)        # "99"
bool(0)        # False
```

Rules worth memorising:

- `int("3.5")` → **ValueError**. The string must look like a whole number. Use `int(float("3.5"))` if needed.
- `int(3.99)` → `3`. It **truncates** toward zero; it doesn't round.
- `int(" 42\n")` → `42`. Surrounding whitespace is fine.
- `float("1e3")` → `1000.0`, and `float("nan")` and `float("inf")` work too.
- `bool(x)` follows **truthiness**: `0`, `0.0`, `""`, `None`, `[]`, `{}` are False, and everything else is True. So `bool("False")` is **True** (non-empty string)!
- `int` + `float` is allowed: `1 + 2.5 == 3.5`. Numbers mix; numbers and strings don't.

## JS → Python

| JS | Python |
|---|---|
| `Number("42")` / `parseInt("42")` | `int("42")` |
| `parseFloat("3.5")` | `float("3.5")` |
| `parseInt("42px")` → `42` | `int("42px")` → **ValueError** |
| `String(99)` / `` `${99}` `` | `str(99)` / `f"{99}"` |
| `Boolean("")` → `false` | `bool("")` → `False` |
| `"5" + 2` → `"52"` | `"5" + 2` → **TypeError** |
| `"5" * 2` → `10` | `"5" * 2` → `"55"` (string repetition!) |
| `NaN` from bad parses | exception from bad parses |

## Examples

[▶ examples/casting.py](examples/casting.py)

Truthiness: what `bool()` (and `if`) thinks is true:

[▶ examples/truthiness.py](examples/truthiness.py)

## Common mistakes

- **`int("3.5")`** → ValueError. Parse as float first, or decide whether you want rounding.
- **`bool("False")` is True.** To parse yes/no text, compare the string: `text.lower() in ("true", "yes", "1")`.
- **Forgetting to cast `input()`**: `input()` always returns a str (next lesson).
- **Assuming `int()` rounds.** `int(2.9) == 2`. Use `round(2.9)` for rounding.
- **`"5" * 2` "works"** and silently gives `"55"`. If the maths looks wrong, check for strings.

## Teach it

- Run a quick "JS or Python?" poll: show `"5" + 2`, `"5" * 2` and `int("42px")`, and have students predict both languages' results.
- Ask "Is it better to crash or to guess?" Python's explicit casting is a design choice, so let the room argue about it for two minutes.
- Exercise 3 (`to_bool`) is good for pair programming. It forces students to think about every input their function might get.
