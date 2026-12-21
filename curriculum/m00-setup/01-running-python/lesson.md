---
title: "Running Python: REPL, scripts, uv"
summary: Python's version of `node`, `node file.js` and `npm`, plus the print-vs-return habit to unlearn.
runtime: browser
originals: [basics__main.py]
requires: []
---

## The idea

There are three ways to run Python, and they map neatly onto what you already do in Node:

1. **REPL**: type `python` (or `uv run python`) and play. Great for checking one-liners.
2. **Script**: `python hello.py` runs a file top to bottom. There is no `main()` you must define.
3. **Project runner**: `uv run hello.py` runs the file inside the project's virtual environment.
   It creates `.venv` and installs dependencies first if needed. Think `npm run`, plus `nvm`, in one fast tool.

Python uses **indentation instead of braces**. A colon `:` opens a block, and the indented lines are the
block. Four spaces is the standard. Mixing tabs and spaces is an error.

`print()` is `console.log()`. But a function that *prints* a value is not the same as a function that
*returns* it. Tests, other functions and the REPL can only use what you **return**.

## JS → Python

| Node / JS | Python |
|---|---|
| `node` (REPL) | `python` or `uv run python` |
| `node app.js` | `python app.py` / `uv run app.py` |
| `package.json` | `pyproject.toml` |
| `node_modules/` | `.venv/` (one per project) |
| `npm install x` | `uv add x` |
| `nvm use 22` | `uv python pin 3.14` |
| `console.log(a, b)` | `print(a, b)` |
| `// comment` | `# comment` |
| `{ … }` blocks | `:` + indentation |
| `;` at line end | nothing |

```js
function greet(name) {
  console.log("Hi " + name);
}
```

```python
def greet(name):
    print("Hi " + name)
```

## Examples

`print` takes any number of values. `sep` controls what goes *between* them and `end` controls what comes after (default `"\n"`).

[▶ examples/hello.py](examples/hello.py)

Blocks are defined by indentation alone:

[▶ examples/indentation.py](examples/indentation.py)

Try it in a terminal:

```bash
uv run python          # REPL; exit with exit() or Ctrl+Z, Enter on Windows
uv run curriculum/m00-setup/01-running-python/examples/hello.py
```

## Common mistakes

- **`python` opens the Microsoft Store on Windows.** Use `uv run python` (or `py`) so you always get the project's interpreter.
- **Installing packages globally with `pip install`.** Use `uv add <pkg>` inside the project instead, so every project has its own `.venv`, just like `node_modules`.
- **Mixing tabs and spaces** → `TabError` / `IndentationError`. Let your editor insert 4 spaces.
- **Printing instead of returning.** `def total(): print(5)` returns `None`, so `total() + 1` crashes.
- **Expecting `print` to return the text.** `x = print("hi")` leaves `x` as `None`.

## Teach it

- Open the REPL on the projector and let students shout expressions at you (`2 ** 100`, `"ha" * 3`). That's a 5-minute hook.
- Live-demo print vs return: write `def double(x): print(x * 2)`, then try `double(3) + 1` and let the `TypeError` happen. Fix it with `return`.
- Have students run the same file three ways (REPL paste, `python`, `uv run`) and explain the difference in one sentence each.
