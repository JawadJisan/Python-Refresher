---
title: Building text output
summary: Tables with computed column widths, `center`/`ljust`, `textwrap`, and reading the old `%` and `.format()` styles you'll meet in other people's code.
runtime: browser
requires: [basics/fstrings-and-format-specifiers, strings/string-methods]
---

## The idea

M1 covered the format mini-language (`:.2f`, `:>8`, `:,`). This lesson is about **laying out** text.

- **Widths can be variables.** Nest braces in the spec: `f"{name:<{width}}"`. Compute the width from your data with `max(len(x) for x in names)`, and the table lines up whatever the data is.
- **String methods for padding:** `s.ljust(10)`, `s.rjust(10)`, `s.center(10, "*")`, `"7".zfill(3)` → `"007"`.
- **Build lines, then join once:** collect strings in a list and finish with `"\n".join(lines)`. That's cleaner and faster than `+=` in a loop.
- **`textwrap`** (standard library):
  - `textwrap.wrap(text, 40)` → list of lines
  - `textwrap.fill(text, 40)` → one string
  - `textwrap.shorten(text, 30, placeholder="…")`
  - `textwrap.dedent()` for indented triple-quoted strings
- **Legacy styles** you'll read but shouldn't write:
  - `"%s is %d" % (name, age)` (printf style, older libraries and `logging`)
  - `"{} is {}".format(name, age)` (Python 2.6 to 3.5 era)
  - Both use the same spec language after the colon: `"{:.2f}".format(x)`.

## JS → Python

| JS | Python |
|---|---|
| `s.padEnd(10)` / `s.padStart(10)` | `s.ljust(10)` / `s.rjust(10)` (or `f"{s:<10}"`) |
| `String(n).padStart(3, "0")` | `str(n).zfill(3)` or `f"{n:03}"` |
| no built-in | `s.center(20, "=")` |
| `lines.join("\n")` | `"\n".join(lines)` |
| `` `${s}`.padEnd(w) `` with computed `w` | `f"{s:<{w}}"` |
| `util.format("%s", x)` (Node) | `"%s" % x` (legacy) |

## Examples

[▶ examples/tables.py](examples/tables.py)

[▶ examples/wrapping_and_legacy.py](examples/wrapping_and_legacy.py)

## Common mistakes

- **Hard-coding column widths.** The table breaks as soon as a longer name shows up. Compute the width from the data.
- **Building big strings with `+=` in a loop.** It works but is clumsy and slower. Append to a list and `join`.
- **Forgetting the inner braces:** `f"{name:<width}"` is an error. It must be `f"{name:<{width}}"`.
- **Trailing whitespace.** `ljust` pads the last column too, which breaks exact-match tests and diffs. Pad only the columns that need it, or `rstrip()` each line.
- **Mixing `%`-style with tuples:** `"%s" % (1, 2)` raises TypeError. Single values need a one-tuple `(x,)` when they might be tuples themselves.

## Teach it

- Print a "receipt" with hard-coded widths, then add an item called "Extra large caramel macchiato". The layout breaks, and the class discovers why computed widths matter.
- `textwrap.fill` on a long paragraph at widths 30 and 60. It's instant, satisfying, and most people don't know it's built in.
- Spend two minutes on `%` and `.format()` purely as reading practice. Show a `logging` call so students know where they'll see it.
