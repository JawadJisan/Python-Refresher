---
title: if, elif, else
summary: Indentation instead of braces, `elif` instead of `else if`, chained comparisons, and no `===`.
runtime: browser
originals: [basics__operators.py]
requires: [basics/variables-and-types]
---

## The idea

```python
if temperature > 30:
    print("hot")
elif temperature > 15:
    print("mild")
else:
    print("cold")
```

- **The colon and the indentation are the syntax.** There are no braces and no parentheses around the condition. Four spaces is the standard. Mixing tabs and spaces gives an `IndentationError`.
- `elif` is one word. Python checks branches top to bottom and runs **only the first** one that matches, so put the most specific condition first.
- `==` compares values, and there is no `===`, because Python never coerces types for you: `1 == "1"` is simply `False`.
- **Comparisons chain:** `0 <= score <= 100` means `0 <= score and score <= 100`. That's the idiomatic range check.
- `is` checks **identity** (the same object), not equality. Use it only for `None` (`if x is None:`), never for numbers or strings.
- A block can't be empty. Use `pass` as a placeholder.

## JS → Python

| JS | Python |
|---|---|
| `if (x > 0) { ... }` | `if x > 0:` + an indented block |
| `else if (...)` | `elif ...:` |
| `===` / `!==` | `==` / `!=` (no coercion, ever) |
| `x >= 0 && x <= 100` | `0 <= x <= 100` |
| `x === null` | `x is None` |
| `{}` (empty block) | `pass` |
| `switch` | `match` (lesson 4) or an `if`/`elif` chain |

## Examples

[▶ examples/grades.py](examples/grades.py)

[▶ examples/comparisons.py](examples/comparisons.py)

## Common mistakes

- **Wrong order of `elif`s.** `if score >= 60: ... elif score >= 90:` never reaches the A, because 95 already matched the first branch.
- **Using `is` for values.** `if isTrue is True` (from the old `operators.py`) works by accident, but `if x is 1000` is a bug waiting to happen. Write `if is_true:` and `if x == 1000:`.
- **Forgetting the colon**, or indenting one line by 3 spaces. Both are syntax errors that point at the line *after* the real problem.
- **`if x = 5:`** is a SyntaxError in Python. Assignment isn't an expression in an `if`, which saves you from a classic JS bug.
- **`else if`** on one line is a SyntaxError. It's `elif`.

## Teach it

- Show a JS `if` and the Python one side by side, then delete the braces and parentheses together.
- Ask the class what `if 0 <= age < 18` means. Chained comparisons are a small joy that sells Python immediately.
- Grade calculator live: write the `elif`s in the wrong order on purpose and let students find out why everyone gets a D.
