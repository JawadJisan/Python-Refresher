---
title: Nested loops
summary: Loops inside loops for grids, pairs and patterns, and how to keep the inner loop's work from exploding.
runtime: browser
originals: [basics__problem.py]
requires: [control-flow/for-loops-and-range]
---

## The idea

The inner loop runs **completely** for each turn of the outer loop:

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()                     # newline after each row
```

- Total work is `outer × inner`: 1,000 × 1,000 is a million steps. Be wary of nesting over big inputs.
- The inner range can depend on the outer variable: `for j in range(i + 1, n)` visits each **pair** once.
- `print(..., end="")` keeps printing on the same line, which is handy for drawing patterns.
- Often you don't need the inner loop at all: `"#" * n` builds a row, `all(...)` / `any(...)` replace "check every item" loops.

## JS → Python

| JS | Python |
|---|---|
| `for (let i...) for (let j...)` | `for i in range(...):` / `for j in range(...):` |
| `"#".repeat(n)` | `"#" * n` |
| `arr.every(x => x % 2 === 0)` | `all(x % 2 == 0 for x in arr)` |
| `arr.some(x => x > 10)` | `any(x > 10 for x in arr)` |
| `process.stdout.write("x")` | `print("x", end="")` |

## Examples

[▶ examples/patterns.py](examples/patterns.py)

[▶ examples/pairs.py](examples/pairs.py)

## Common mistakes

- **Reusing the same loop variable** (`for i ...: for i ...:`). The inner loop clobbers the outer one's value.
- **Forgetting the newline** after the inner loop, so the whole grid prints on one line.
- **Visiting pairs twice** (and pairing an item with itself). Start the inner range at `i + 1`.
- **`break` only exits the inner loop.** To stop both, return from a function or use a flag (next lesson).
- **Automating the keyboard to "print".** The old `problem.py` used `pyautogui` to type `#` characters into another window. Build the string and `print` it instead.

## Teach it

- Draw the triangle on the board as rows and columns. Students see that row `i` has `i` characters, which leads to `"#" * i`.
- Count the steps: have students predict how many times the inner body runs for n = 3, then n = 1,000.
- Pairs: have the class shake hands with each person once and count. That's `range(i + 1, n)`.
