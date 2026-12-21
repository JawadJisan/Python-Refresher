---
title: Indexing & slicing
summary: Negative indexes, `[start:stop:step]` slices that never raise IndexError, and `[::-1]`, the one-character reverse.
runtime: browser
requires: [strings/string-methods]
demo: slice
---

## The idea

```text
 P  y  t  h  o  n
 0  1  2  3  4  5     positive index
-6 -5 -4 -3 -2 -1     negative index (from the end)
```

- `s[0]` is the first character and `s[-1]` the last. No `s[s.length - 1]` gymnastics.
- **Slices** `s[start:stop:step]` return a new string. `start` is included, `stop` is excluded, and any part can be left out:
  - `s[:3]` → first 3, `s[3:]` → everything after the first 3, `s[-3:]` → last 3
  - `s[::2]` → every second character, `s[::-1]` → **reversed**
- Slices **never raise IndexError**: `"abc"[1:100]` is `"bc"` and `"abc"[5:]` is `""`. A plain index out of range still raises one.
- All of this works the same on **lists and tuples** (M4), so learn it once.

## JS → Python

| JS | Python |
|---|---|
| `s[s.length - 1]` / `s.at(-1)` | `s[-1]` |
| `s.slice(1, 4)` | `s[1:4]` |
| `s.slice(-3)` | `s[-3:]` |
| `s.split("").reverse().join("")` | `s[::-1]` |
| `s.substring(2)` | `s[2:]` |
| `s.charAt(10)` → `""` | `s[10]` → IndexError (but `s[10:11]` → `""`) |

## Examples

[▶ examples/slicing.py](examples/slicing.py)

## Common mistakes

- **Off-by-one with `stop`.** `s[0:3]` is 3 characters (indexes 0, 1 and 2). The length of a slice is `stop - start`.
- **`s[-0]`** is the same as `s[0]`, so the last item is `s[-1]`.
- **Expecting an IndexError from a slice.** `s[:100]` quietly returns the whole string, which can hide a bug.
- **Negative step with the wrong bounds.** `s[1:4:-1]` is `""`. With a negative step, start must be greater than stop: `s[4:1:-1]`.

## Teach it

- Draw the index ruler (above) on the board, with both rows. Then ask the class for `s[-3:]` and `s[1:-1]`.
- Have students "reverse a string" in JS from memory, then show `[::-1]`. They'll smile.
- Palindrome checker: one line with `[::-1]` and a cleaned string. It's a great 5-minute in-class exercise.
