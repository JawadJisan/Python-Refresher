---
title: while loops
summary: Loop while a condition holds. Good for "until the user gets it right", with no `do...while` and no `i++`.
runtime: browser
originals: [basics__whileLoop.py, mosh__while.py]
requires: [control-flow/if-elif-else]
---

## The idea

```python
n = 3
while n > 0:
    print(n)
    n -= 1          # forget this and the loop never ends
print("liftoff")
```

- Use `while` when you **don't know how many times** you'll loop: retrying input, waiting for a condition, simulating until a goal is reached. When you're walking over a collection or a range, use `for` (next lesson).
- There's no `do...while`. The idiom is `while True:` with a `break` once the work is done:

```python
while True:
    answer = input("Continue? (y/n) ")
    if answer in ("y", "n"):
        break
```

- **Every** loop needs something that eventually makes the condition false, or a `break`. In the playground, press **Stop** if you write an infinite loop.

## JS → Python

| JS | Python |
|---|---|
| `while (n > 0) { n--; }` | `while n > 0:` / `n -= 1` |
| `do { ... } while (cond);` | `while True:` ... `if not cond: break` |
| `let i = 0; while (i < 5) {...; i++}` | usually `for i in range(5):` instead |

## Examples

[▶ examples/while_basics.py](examples/while_basics.py)

Type a few answers into the stdin box (one per line) and press Run:

[▶ examples/input_loop.py](examples/input_loop.py)

## Common mistakes

- **Forgetting to update the loop variable.** That's an infinite loop. The old `whileLoop.py` gets it right with `num += 1`. Check every `while` you write for the line that moves it forward.
- **Updating in the wrong place.** In the old `whileLoop.py` the `continue` version increments *before* `continue`. If the `+= 1` came after it, the loop would hang at 3 forever.
- **`while` with a counter for a fixed number of steps.** `for i in range(10)` is clearer and can't loop forever.
- **Off-by-one:** `while i < 10` vs `while i <= 10`. Trace the first and last iteration.

## Teach it

- Live-code a countdown and "forget" the `n -= 1`. Show the Stop button, then fix it.
- The input-validation loop (`while True` + `break`) is the pattern students reuse most. Build it together and keep it on the board.
- Ask "how many years until $100 doubles at 7%?" It's a natural `while` because you don't know the count up front.
