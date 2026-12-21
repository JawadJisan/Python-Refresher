---
title: Logic & truthiness
summary: "`and`/`or`/`not` instead of `&&`/`||`/`!`, what counts as falsy, and why `or` returns a value, not a bool."
runtime: browser
originals: [basics__operators.py]
requires: [control-flow/if-elif-else, basics/type-casting]
---

## The idea

- The logical operators are words: `and`, `or`, `not`. Like JS, `and` and `or` **short-circuit** and return **one of the operands**, not necessarily `True`/`False`:
  `"" or "guest"` → `"guest"`, `0 and crash()` → `0` (and `crash()` never runs).
- **Falsy values:** `False`, `None`, `0`, `0.0`, `""`, and **empty containers**: `[]`, `{}`, `set()`, `()`. Everything else is truthy.
  - Big difference from JS: an **empty list or dict is falsy** in Python, so `if items:` means "if there's anything in the list".
  - `"0"` and `"False"` are non-empty strings, so they're truthy, same as JS.
- `in` / `not in` test membership: `"a" in "cat"`, `3 in [1, 2, 3]`, `"key" in my_dict`.
- `not` binds loosely: `not a == b` means `not (a == b)`. Prefer `a != b`.
- Turn anything into a real bool with `bool(x)`.

## JS → Python

| JS | Python |
|---|---|
| `a && b`, `a \|\| b`, `!a` | `a and b`, `a or b`, `not a` |
| `name ?? "guest"` | `name if name is not None else "guest"` (no `??`) |
| `name \|\| "guest"` | `name or "guest"` |
| `if (arr.length)` | `if arr:` |
| `if (Object.keys(obj).length)` | `if obj:` |
| `arr.includes(x)` | `x in arr` |
| `!!value` | `bool(value)` |

## Examples

[▶ examples/truthiness.py](examples/truthiness.py)

[▶ examples/short_circuit.py](examples/short_circuit.py)

## Common mistakes

- **Writing `&&` or `||`.** That's a SyntaxError. And `&`/`|` are *bitwise* operators, which "work" on bools but don't short-circuit.
- **`if len(items) > 0:`** works, but `if items:` is the Pythonic way.
- **`if x == True:` or `if x is True:`.** Just write `if x:`.
- **`or` as a default when 0 is valid.** `count = user_count or 10` replaces a real `0` with 10. Check `is None` instead.
- **`if day == "sat" or "sun":`** is always true, because `"sun"` is truthy on its own. Write `if day in ("sat", "sun"):`.

## Teach it

- Put a list of values on the board (`0`, `"0"`, `[]`, `[0]`, `None`, `" "`, `{}`) and have students vote truthy or falsy. The empty list is the one JS developers get wrong.
- Demo `day == "sat" or "sun"` and let the class figure out why every day is the weekend.
- Short-circuit as a guard: `if user and user.is_admin:` never crashes on `None`.
