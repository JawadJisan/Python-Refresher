---
title: Arithmetic & the math module
summary: Two kinds of division, floor vs truncate, banker's rounding, no ++, and the handy bits of `math`.
runtime: browser
originals: [cs50__calculator.py, basics__operators.py]
requires: [basics/variables-and-types]
---

## The idea

| Operator | Meaning | Example |
|---|---|---|
| `+ - *` | as usual | `7 * 3 == 21` |
| `/` | true division, **always a float** | `7 / 2 == 3.5`, `6 / 2 == 3.0` |
| `//` | floor division (rounds **down**) | `7 // 2 == 3`, `-7 // 2 == -4` |
| `%` | remainder, sign follows the **divisor** | `-7 % 3 == 2` |
| `**` | power | `2 ** 10 == 1024` |
| `divmod(a, b)` | `(a // b, a % b)` in one go | `divmod(130, 60) == (2, 10)` |

- There's no `++` or `--`. Write `count += 1`. All the augmented forms exist: `-=`, `*=`, `/=`, `//=`, `**=`.
- `round(2.5) == 2` and `round(3.5) == 4`. Python uses **banker's rounding** (round half to even). `round(x, 2)` rounds to 2 decimals.
- Floats are IEEE-754, same as JS: `0.1 + 0.2 == 0.30000000000000004`. Compare floats with `math.isclose()`, and use `decimal.Decimal` for money if precision matters.
- `abs()`, `min()`, `max()`, `sum()`, `pow()` and `round()` are built-ins. Everything else lives in `import math`: `math.sqrt`, `math.ceil`, `math.floor`, `math.pi`, `math.hypot`, `math.isclose`, `math.prod`.

## JS → Python

| JS | Python |
|---|---|
| `7 / 2` → `3.5` | `7 / 2` → `3.5` |
| `Math.floor(7 / 2)` | `7 // 2` |
| `Math.trunc(-7 / 2)` → `-3` | `int(-7 / 2)` → `-3` (`//` gives `-4`!) |
| `-7 % 3` → `-1` | `-7 % 3` → `2` |
| `2 ** 10` | `2 ** 10` |
| `i++` | `i += 1` |
| `Math.round(2.5)` → `3` | `round(2.5)` → `2` (banker's) |
| `Math.sqrt(x)`, `Math.PI` | `math.sqrt(x)`, `math.pi` |
| `Math.max(...arr)` | `max(arr)` |
| `Number.EPSILON` checks | `math.isclose(a, b)` |

## Examples

[▶ examples/operators.py](examples/operators.py)

[▶ examples/math_module.py](examples/math_module.py)

## Common mistakes

- **Expecting `/` to give an int.** Use `//` when you want whole numbers, such as indexes or counts.
- **Assuming `//` truncates.** It floors, which matters for negative numbers.
- **`i++`** is a SyntaxError (and `++i` is silently just `i`!).
- **Comparing floats with `==`.** Use `math.isclose(a, b)`.
- **`from math import *`** (like the old `builtInModules.py`). It pollutes your namespace. Write `import math` and then `math.sqrt`.
- **Rounding money with `round()` and expecting school rounding.** `round(0.125, 2) == 0.12`.

## Teach it

- Start with the JS developers' favourite: `0.1 + 0.2`. Show that it's the same in both languages, because it's about floats, not about JS.
- Put `-7 // 2`, `-7 % 3` and `round(2.5)` on the board and have students predict them. Most will get them wrong, which makes them memorable.
- `divmod` is a great "aha": converting seconds to minutes:seconds in one line.
