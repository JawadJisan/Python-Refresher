---
title: Magic (dunder) methods
summary: Make your objects print nicely, compare, add, get measured with len, and work with `in` and `[]`, by implementing `__repr__`, `__eq__`, `__add__`, `__len__` and friends.
runtime: browser
originals: [classobj__school.py]
requires: [oop/classes-and-objects]
---

## The idea

Python operators and built-ins call **double-underscore ("dunder") methods** on your objects:

| You write | Python calls |
|---|---|
| `repr(x)`, shown in the REPL, lists and debuggers | `x.__repr__()` |
| `str(x)`, `print(x)`, f-strings | `x.__str__()` (falls back to `__repr__`) |
| `a == b` | `a.__eq__(b)` |
| `a < b` (and so sorting) | `a.__lt__(b)` |
| `a + b` | `a.__add__(b)` |
| `len(x)` | `x.__len__()` |
| `item in x` | `x.__contains__(item)` |
| `x[i]` | `x.__getitem__(i)` |
| `for v in x` | `x.__iter__()` (M8) |
| `if x:` | `x.__bool__()`, falling back to `__len__` |
| `hash(x)`, dict keys, sets | `x.__hash__()` |

- **Always write `__repr__`.** Aim for something that looks like the code that rebuilds the object: `Money(12.5, 'USD')`. Add `__str__` only when users need a different, friendlier text.
- **`__repr__` must return a string and must not print.** The original `School.__repr__` prints the whole school and returns "All Done for now".
- Return **`NotImplemented`** from `__eq__` or `__add__` for types you don't support. Python then tries the other operand, or raises a clean TypeError.
- Defining `__eq__` sets `__hash__` to None, so objects become unhashable. Define `__hash__` too (from the same fields) if they should work in sets and as dict keys, or use a frozen dataclass (next lesson).
- `functools.total_ordering` fills in `<=`, `>` and `>=` from `__eq__` plus `__lt__`.

## JS → Python

| JS | Python |
|---|---|
| `toString()` | `__str__` |
| `util.inspect.custom` / console display | `__repr__` |
| no operator overloading | `__add__`, `__eq__`, `__lt__`, ... |
| `valueOf()` for comparisons | `__lt__` / `__eq__` |
| `get length()` | `__len__` |
| `[Symbol.iterator]` | `__iter__` |
| `a === b` (identity) | `a is b`. `==` uses `__eq__` |

## Examples

[▶ examples/money.py](examples/money.py)

## Common mistakes

- **Printing inside `__repr__`/`__str__`** instead of returning a string.
- **`__eq__` without a type check.** Comparing with `None` or an int crashes with AttributeError. Use `if not isinstance(other, Money): return NotImplemented`.
- **Mutable objects that are hashable.** If the fields used in `__hash__` change, the object gets lost inside a set or dict.
- **Raising TypeError yourself** instead of returning `NotImplemented` blocks Python's reflected operations (`__radd__`).

## Teach it

- Run the original `School`: printing it triggers prints from inside `__repr__`. Refactor it to build and return one string.
- Build `Money` step by step: repr, then ==, then +, then sorting a list of Money. Each dunder unlocks one more piece of syntax.
- Show `sum(list_of_money, Money(0, "USD"))`. `sum` simply uses `+`, so it works once `__add__` exists.
