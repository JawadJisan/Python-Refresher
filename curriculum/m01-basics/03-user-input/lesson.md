---
title: User input
summary: input() always returns a str. Clean it, cast it, and keep the I/O away from your logic.
runtime: browser
originals: [basics__input.py, cs50__print.py]
requires: [basics/type-casting]
---

## The idea

`input(prompt)` prints the prompt, waits for a line, and returns it **as a string**, without the trailing newline:

```python
name = input("Name? ")              # "  ada lovelace "
name = name.strip().title()         # "Ada Lovelace"
age = int(input("Age? "))           # cast it, or you'll get "36" not 36
```

The pro habit is to **separate getting input from using it**. Put the logic in a function that takes plain values and returns a result, and keep `input()`/`print()` in a thin `main()`:

```python
def greeting(name: str) -> str:      # pure: easy to test
    return f"Hello, {name.strip().title()}!"

def main():                          # I/O only
    print(greeting(input("Name? ")))
```

You test `greeting()` directly. To test `main()`, pytest can fake `input` (with `monkeypatch`) and capture the output (with `capsys`).
In the playground, type your answers into the **stdin** box (one line per `input()` call) before pressing Run.

## JS → Python

| Node / browser JS | Python |
|---|---|
| `prompt("Name?")` (browser) | `input("Name? ")` |
| `readline.question(q, cb)` (Node, async) | `input(q)` (blocking, simple) |
| returns `string \| null` | always returns `str` (raises `EOFError` if input ends) |
| `Number(prompt("Age?"))` | `int(input("Age? "))` |
| `str.trim()` | `str.strip()` |

## Examples

Type into the stdin box: first line a name, second line a birth year.

[▶ examples/ask_age.py](examples/ask_age.py)

Splitting a single line into several values:

[▶ examples/two_numbers.py](examples/two_numbers.py)

## Common mistakes

- **Doing maths on the raw string**: `input("Age? ") + 1` → TypeError.
- **Not stripping**: `" yes" == "yes"` is False. Clean input with `.strip()` (and `.lower()` for commands).
- **Crashing on bad input**: `int("ten")` raises ValueError. Validate, or use try/except (M8).
- **Mixing logic and I/O** in one big function, which can't be tested without typing. Keep logic pure.
- **Prompt without a trailing space**: `input("Age?")` makes the cursor stick to the `?`.

## Teach it

- Live-code a "birth year → age" script the naive way, then type `twenty`. Let it crash, and ask what should happen instead.
- Refactor it on screen into `age_from_year(year, current)` + `main()`. Students see that the pure function can be tested in one line.
- Mention that browser `prompt()` is the closest JS analogue. Node's `readline` is async, so Python is *simpler* here.
