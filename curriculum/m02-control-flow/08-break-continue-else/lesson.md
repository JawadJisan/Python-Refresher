---
title: break, continue & loop else
summary: Skip, stop early, and Python's odd-but-useful `for ... else` that runs only when the loop wasn't broken.
runtime: browser
originals: [basics__whileLoop.py]
requires: [control-flow/while-loops, control-flow/for-loops-and-range]
---

## The idea

- `continue` skips the rest of this iteration and moves to the next one.
- `break` leaves the loop immediately.
- **Loop `else`**: a `for` or `while` can have an `else:` block, which runs **only if the loop finished without `break`**. Read it as "no break". It's perfect for searches:

```python
for n in numbers:
    if n < 0:
        print("found a negative:", n)
        break
else:
    print("all non-negative")       # only when the loop never hit break
```

- To get out of **nested** loops, put them in a function and `return`. That's cleaner than flags.
- Inside a function, `return` from the middle of a loop is often the simplest "break and give back a value".

## JS → Python

| JS | Python |
|---|---|
| `break`, `continue` | `break`, `continue` (same) |
| `outer: for (...) { ... break outer; }` | no labels: wrap the loops in a function and `return` |
| `let found = false; for ... { found = true; break }` then `if (!found)` | `for ...: ... break` + `else:` |
| `arr.find(...)` | a loop with `return`, or `next((x for x in arr if ...), None)` |

## Examples

[▶ examples/skip_and_stop.py](examples/skip_and_stop.py)

[▶ examples/loop_else.py](examples/loop_else.py)

## Common mistakes

- **Thinking loop `else` means "if the loop didn't run".** It runs whenever there was no `break`, including after a normal full loop over an empty list.
- **`continue` before the counter update in a `while`** gives an infinite loop. The old `whileLoop.py` increments first for exactly this reason.
- **Indenting the `else` under the `if`.** Then it's an if/else, not a loop/else. The `else` must line up with the `for`.
- **Flag variables everywhere.** Usually `for`/`else`, or a small function with `return`, says it more clearly.

## Teach it

- Write a prime check with a `found` flag first, then delete the flag and use `for`/`else`. Ask students to say "else" as "no break" out loud.
- Draw a grid search on the board and ask how to stop *both* loops. Arrive at "make it a function and `return`".
- Show the old `whileLoop.py` `continue` example and ask what happens if `num2 += 1` moves below the `continue`.
