---
title: f-strings & format specifiers
summary: Template literals with superpowers. Learn the `:` mini-language for decimals, commas, padding and alignment.
runtime: browser
originals: [cs50__calculator.py, cs50__print.py]
requires: [basics/variables-and-types]
---

## The idea

An **f-string** is a string with an `f` prefix. Anything inside `{}` is evaluated:

```python
name, total = "Ada", 1234.5
f"Hi {name}, you owe ${total}"          # 'Hi Ada, you owe $1234.5'
f"{name.upper()} has {len(name)} letters"
```

After a colon you can add a **format spec** that controls how the value is shown:

| Spec | Meaning | `f"{x:SPEC}"` with … | Result |
|---|---|---|---|
| `.2f` | 2 decimals | `3.14159` | `3.14` |
| `,` | thousands separator | `1234567` | `1,234,567` |
| `,.2f` | both | `1234.5` | `1,234.50` |
| `.1%` | percent (×100) | `0.256` | `25.6%` |
| `>8` | right-align in 8 chars | `"hi"` | `      hi` |
| `<8` / `^8` | left / centre | `"hi"` | `hi      ` / `   hi   ` |
| `.<10` | fill with `.` | `"tea"` | `tea.......` |
| `05d` | zero-pad ints | `42` | `00042` |
| `+` | always show sign | `5` | `+5` |
| `b` / `x` | binary / hex | `255` | `11111111` / `ff` |

Two more tricks: `f"{x=}"` prints `x=42`, which is handy for debugging, and `f"{x!r}"` shows the `repr` (with quotes for strings).

## JS → Python

| JS | Python |
|---|---|
| `` `Hi ${name}` `` | `f"Hi {name}"` |
| `n.toFixed(2)` | `f"{n:.2f}"` |
| `n.toLocaleString()` | `f"{n:,}"` |
| `s.padStart(8)` | `f"{s:>8}"` or `s.rjust(8)` |
| `s.padEnd(8, ".")` | `f"{s:.<8}"` or `s.ljust(8, ".")` |
| `String(n).padStart(5, "0")` | `f"{n:05d}"` |
| `console.log({x})` | `print(f"{x=}")` |
| multi-line `` `…` `` | `f"""…"""` |

## Examples

[▶ examples/fstrings.py](examples/fstrings.py)

A receipt, where alignment does all the work:

[▶ examples/receipt.py](examples/receipt.py)

## Common mistakes

- **Forgetting the `f`**: `"Hi {name}"` prints the braces literally.
- **Rounding with `round()` for display.** `round(2.5)` → `2`, and `round(1.0, 2)` → `1.0` (not `1.00`). For *showing* numbers, use `:.2f`.
- **Same quote type inside and out** (`f"{d["key"]}"`) only works on Python 3.12+. Use the other quote type for portability: `f"{d['key']}"`.
- **Literal braces**: write `{{` and `}}` to output `{` and `}`.
- **Building strings with `+` and `str()`** everywhere. It works, but f-strings are clearer and faster.

## Teach it

- Show the JS template literal and the f-string side by side. Students get it in 10 seconds, so spend the rest of the time on the format spec table.
- Hand out a "receipt challenge": print a 3-item receipt with aligned prices and a total. It covers `<`, `>`, `.2f` and `,` in one task.
- Teach `f"{x=}"` early. It becomes students' favourite debugging tool.
