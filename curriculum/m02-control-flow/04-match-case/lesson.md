---
title: match-case
summary: Python's `switch`, except it also destructures lists, tuples and dicts. Plus the bare-name trap that matches everything.
runtime: browser
requires: [control-flow/if-elif-else]
---

## The idea

`match` (Python 3.10+) compares a value against **patterns**, top to bottom, and runs the first `case` that fits. No `break` is needed and nothing falls through.

```python
match status:
    case 200 | 201:              # literal patterns, | means "or"
        print("ok")
    case 404:
        print("not found")
    case _:                      # wildcard = default
        print("something else")
```

Where it beats `switch`: patterns can **take values apart**.

```python
match command.split():
    case ["go", direction]:      # a list of exactly two items, first is "go"
        print(f"going {direction}")
    case ["take", *items]:       # *items collects the rest
        print(f"taking {items}")
    case {"type": "circle", "r": r}:   # dicts: these keys (extra keys are fine)
        print(f"circle radius {r}")
    case (x, 0) if x > 0:        # tuple pattern plus a guard
        print("positive x-axis")
```

- `case _:` is the default. Put it last.
- A **bare name** in a pattern *captures* the value: it doesn't compare against a variable (see Common mistakes).
- For three or four simple values, `if`/`elif` is still fine. `match` shines when the value has a **shape**.

## JS → Python

| JS | Python |
|---|---|
| `switch (x) { case 1: ...; break; }` | `match x:` / `case 1:` (no break, no fall-through) |
| `case 1: case 2:` (fall-through) | `case 1 \| 2:` |
| `default:` | `case _:` |
| `const [cmd, arg] = parts` + `if` | `case [cmd, arg]:` |
| `if (obj.type === "circle") { const { r } = obj }` | `case {"type": "circle", "r": r}:` |

## Examples

[▶ examples/match_basics.py](examples/match_basics.py)

[▶ examples/match_shapes.py](examples/match_shapes.py)

## Common mistakes

- **Matching against a variable by name.** `case NOT_FOUND:` doesn't compare with your `NOT_FOUND = 404`. It **captures** anything into a new variable called `NOT_FOUND`, so the first such case always wins. Use dotted names (`case Status.NOT_FOUND:`, `case http.NOT_FOUND:`) or literals.
- **Expecting fall-through** like `switch`. Each case is separate. Combine values with `|`.
- **Forgetting `case _:`.** If nothing matches, nothing happens and there's no error. That's often a silent bug.
- **A list pattern of the wrong length.** `case ["go", d]` doesn't match `["go"]` or `["go", "north", "fast"]`.
- **Using it on Python < 3.10.** It's a SyntaxError there.

## Teach it

- Start with an HTTP status `switch` that students know from JS, then convert it to `match`. They'll notice there's no more `break`.
- Then the text adventure: `match input().split()` with `["go", direction]`. That's the moment it clicks that this is not a switch.
- Demo the capture trap live with `OK = 200` and `case OK:`. Everyone remembers it after seeing 404 come back as "OK".
