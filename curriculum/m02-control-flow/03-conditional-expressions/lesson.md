---
title: Conditional expressions
summary: Python's ternary reads like English, `a if cond else b`, plus `min`/`max` tricks that replace many ifs.
runtime: browser
requires: [control-flow/if-elif-else]
---

## The idea

```python
label = "even" if n % 2 == 0 else "odd"
```

- The order is **value-if-true, condition, value-if-false**. It reads like a sentence: *"even if n is divisible by 2, else odd"*.
- It's an **expression**, so it works anywhere a value goes: in an f-string, a `return`, a function argument.
- Keep it short. If you need to nest it, or it doesn't fit on one line, use a normal `if`/`else`.
- Many "pick one of two numbers" ifs are really `min`/`max`: `max(0, balance)`, `min(score, 100)`, and clamping with `max(low, min(value, high))`.

## JS → Python

| JS | Python |
|---|---|
| `cond ? a : b` | `a if cond else b` |
| `` `${n} item${n === 1 ? "" : "s"}` `` | `f"{n} item{'' if n == 1 else 's'}"` |
| `Math.max(0, x)` | `max(0, x)` |
| `Math.min(Math.max(x, lo), hi)` | `max(lo, min(x, hi))` |

## Examples

[▶ examples/ternary.py](examples/ternary.py)

## Common mistakes

- **Writing it JS-style:** `cond ? a : b` is a SyntaxError.
- **Forgetting the `else`.** `x = a if cond` is incomplete, because an expression must always produce a value.
- **Nesting ternaries** until nobody can read them. Two levels is the absolute maximum, and one is better.
- **Using a ternary just for side effects:** `print("a") if x else print("b")`. Use an `if` statement for actions.

## Teach it

- Read one aloud in English. Students remember the order once they hear "A if condition else B".
- Pluralising in an f-string is the killer use case. Everyone has printed "1 items" at some point.
- Show `max(lo, min(x, hi))` as "clamp" and challenge students to write it with ifs. Then compare.
