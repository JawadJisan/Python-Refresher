---
title: Debugging
summary: "A repeatable way to find bugs: read the traceback bottom-up, make the bug happen in a tiny test, look with `print(f\"{x=}\")` and `repr`, then step through with `breakpoint()` and pdb. Plus five classic Python bugs to fix."
runtime: browser
requires: [setup/reading-tracebacks, advanced/exceptions, testing/pytest-basics]
map_example: examples/look_inside.py
---

## The idea

Debugging goes faster with a routine than with guessing:

1. **Read the traceback from the bottom.** The last line is the error type and message. The frame just above it is where it happened. Walk upward until you reach *your* code (M0).
2. **Reproduce it small.** Turn the failing input into a test. Now you can rerun it in a second, and once it passes it stays fixed.
3. **Look, don't guess.** Print the values at the point of failure:
   - `print(f"{total=}")` prints `total=42`, name included.
   - `print(repr(text))` shows what `print(text)` hides: `'42\n'`, `' 7'`, the difference between `'1'` and `1`, and `None`.
   - `type(x)` answers "why does `+` concatenate instead of add?"
4. **Step through it.** Put `breakpoint()` on the line before the problem and run the script locally. Python stops there in **pdb**:

| pdb command | Does |
|---|---|
| `p total` / `pp data` | print (pretty-print) a value |
| `n` | next line (step over calls) |
| `s` | step into the call on this line |
| `c` | continue to the next breakpoint |
| `l` / `ll` | show code around here / the whole function |
| `w` | where am I (the call stack) |
| `q` | quit |

`uv run pytest --pdb` drops into pdb at the first failing test. VS Code's debugger does the same with buttons. Set `PYTHONBREAKPOINT=0` to turn every `breakpoint()` off.

5. **Fix the cause, keep the test.** Explain the bug in one sentence before changing code. If you can't, you haven't found it yet.

`assert` in your own code documents what you believe (`assert total >= 0, total`) and fails loudly the moment it stops being true.

The exercises are five bugs that bite every Python developer at least once:
- a mutable default argument
- an off-by-one in a range
- a name that shadows a built-in
- `is` where `==` was meant
- removing items from a list while looping over it

## JS → Python

| JS / TS | Python |
|---|---|
| `console.log({ total })` | `print(f"{total=}")` |
| `console.log(JSON.stringify(s))` | `print(repr(s))` |
| `debugger;` | `breakpoint()` |
| DevTools step over / into / resume | pdb `n` / `s` / `c` |
| `console.trace()` | `traceback.print_stack()` |
| `console.assert(cond, msg)` | `assert cond, msg` |
| `vitest --inspect-brk` | `pytest --pdb` |

## Examples

[▶ examples/look_inside.py](examples/look_inside.py)

[▶ examples/pdb_demo.py](examples/pdb_demo.py)

`pdb_demo.py` stops in the debugger only when you run it locally with `--debug`: `uv run python pdb_demo.py --debug`. The browser has no interactive terminal for pdb.

## Common mistakes

- **Changing code until the error goes away.** Then you don't know why it's fixed, or whether it is.
- **Reading the top of the traceback.** The answer is at the bottom.
- **`print(x)` when the problem is the type or invisible whitespace.** Use `repr(x)` or `f"{x=}"`.
- **Committing a `breakpoint()`.** CI hangs or fails waiting for input. Search for it before you push (Ruff's `T100` rule catches it).
- **Catching the exception to make the traceback disappear** (`except Exception: pass`). The bug is still there, just silent now.
- **Fixing the bug without a test.** It comes back.

## Teach it

- Paste a real 20-line traceback and ask students to find the one line that matters, as fast as they can.
- Live-debug the mutable default bug with `print(f"{tags=}")`, then with `breakpoint()`. Show `id(tags)` staying the same between calls.
- Make "write a failing test first" a rule for every bug fix in class.
