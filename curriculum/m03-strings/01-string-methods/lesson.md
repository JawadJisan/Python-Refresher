---
title: Strings & their methods
summary: Single, double and triple quotes, immutability, and the dozen methods (`split`, `join`, `strip`, `replace`...) that do most of the work.
runtime: browser
originals: [basics__string1.py, mosh__string.py]
requires: [basics/variables-and-types]
---

## The idea

- `'single'` and `"double"` quotes are identical. Pick the one that avoids escaping: `"it's"` or `'say "hi"'`.
- `"""Triple quotes"""` span several lines. They're also how docstrings are written.
- Escapes work as in JS: `\n`, `\t`, `\\`, `\'`. A **raw string** `r"C:\new"` turns escapes off, which is useful for Windows paths and regex.
- **Strings are immutable.** `s[0] = "J"` is a TypeError. Every method **returns a new string**, and the original is unchanged.
- Strings are sequences, so `len(s)`, `for ch in s`, `"sub" in s` and indexing all work.

The everyday methods:

| Method | Does |
|---|---|
| `s.lower()`, `s.upper()`, `s.title()`, `s.capitalize()` | change case |
| `s.strip()`, `s.lstrip()`, `s.rstrip()` | trim whitespace (or given chars) |
| `s.split(sep)` / `sep.join(items)` | string ⇄ list |
| `s.replace(old, new)` | replace **all** occurrences (no regex needed) |
| `s.startswith(x)`, `s.endswith(x)` | prefix/suffix check (accepts a tuple) |
| `s.find(x)` → index or -1, `s.index(x)` → index or ValueError | search |
| `s.count(x)` | count occurrences |
| `s.isdigit()`, `s.isalpha()`, `s.isspace()` | character checks |
| `s.removeprefix(x)`, `s.removesuffix(x)` | strip an exact prefix/suffix |

## JS → Python

| JS | Python |
|---|---|
| `s.length` | `len(s)` |
| `s.toUpperCase()` | `s.upper()` |
| `s.trim()` | `s.strip()` |
| `s.includes("x")` | `"x" in s` |
| `s.split(",")` | `s.split(",")` (same) |
| `arr.join(", ")` | `", ".join(arr)` (on the separator!) |
| `s.replaceAll("a", "b")` | `s.replace("a", "b")` (already replaces all) |
| `s.indexOf("x")` | `s.find("x")` |
| `` `multi\nline` `` template | `"""multi\nline"""` |
| `"ab".repeat(3)` | `"ab" * 3` |

## Examples

[▶ examples/quotes_and_escapes.py](examples/quotes_and_escapes.py)

[▶ examples/methods.py](examples/methods.py)

## Common mistakes

- **Calling a method and ignoring the result.** `name.strip()` alone does nothing visible. Write `name = name.strip()`. The old `mosh__string.py` shows this: `course.upper()` prints uppercase, but `course` itself is unchanged.
- **`list.join(",")`** doesn't exist. It's `",".join(list)`, and every item must already be a string: `",".join(map(str, numbers))`.
- **`s.split(" ")` vs `s.split()`.** With no argument, it splits on any run of whitespace and drops empty strings. With `" "` you get `""` items for double spaces.
- **Trying to change a character** with `s[0] = "x"`. Build a new string: `"x" + s[1:]`.
- **A file named `string.py`** shadows the standard `string` module (see the stuck log).

## Teach it

- Immutability demo: `s = "hello"`, `s.upper()`, `print(s)`. Students expect "HELLO". Then `s = s.upper()`.
- `", ".join(...)`: put the JS version next to it and joke that Python's join is "backwards". Then explain that the separator knows how to join any iterable, not just lists.
- Clean a messy CSV line live: `"  Ada , Lovelace ,1815 "` → `["Ada", "Lovelace", "1815"]` with `split` + `strip`.
