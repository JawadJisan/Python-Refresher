---
title: Your own modules & __main__
summary: Split code across files, import it, and use `if __name__ == "__main__":` so a file works both as a script and as an importable module.
runtime: browser
originals: [basics__builtInFn.py]
requires: [modules/imports]
---

## The idea

Any `.py` file is a module. Put `greetings.py` next to `main.py` and `import greetings` just works:

```python
# greetings.py
def greet(name):
    return f"Hello, {name}!"

# main.py
from greetings import greet
print(greet("Ada"))
```

**Importing runs the whole file** from top to bottom, once. So top-level `print()` calls, `input()` prompts, or slow work fire **as soon as someone imports the module**, and that includes your tests.

That's what the guard is for:

```python
def main():
    print(greet("world"))

if __name__ == "__main__":     # True only when this file is run directly
    main()
```

- When you run `python greetings.py`, its `__name__` is `"__main__"`. When it's imported, `__name__` is `"greetings"`.
- The convention: definitions at the top level, a `main()` function for the program, and the guard at the bottom. Every project in this course follows it, which is why the tests can import your code without it asking for input.
- Scripts that take arguments read them from `sys.argv`, or better, through **`argparse`**. Write `main(argv=None)` so tests can pass arguments in.
- `python -m package.module` runs a module **as a script**, with the project root on the import path. This is how `python -m pytest` and `uv run -m http.server` work.

## JS → Python

| Node / JS | Python |
|---|---|
| `module.exports = { greet }` / `export function` | nothing to do: every top-level name is importable |
| `require.main === module` | `if __name__ == "__main__":` |
| `import.meta.url === ...` (ESM main check) | same guard |
| `process.argv.slice(2)` | `sys.argv[1:]` |
| `commander` / `yargs` | `argparse` (standard library) |
| `node -e` / `npx pkg` | `python -c` / `python -m module` |

## Examples

[▶ examples/greeter/main.py](examples/greeter/main.py)

[▶ examples/who_am_i.py](examples/who_am_i.py)

## Common mistakes

- **No guard.** Importing your module for a test starts the whole program, and the test hangs waiting on `input()`.
- **A typo in the guard:** `if __name__ == "main":` (missing underscores) is simply never true.
- **Old-style relative imports** in a plain script (`from .greetings import greet`) give `ImportError: attempted relative import with no known parent package`. In a script, use `from greetings import greet`. Relative imports are for packages (next lesson).
- **The original `from function import doubleIt`** only works when it's run from the folder containing `function.py`. Python looks next to the **script being run**, not the current file of an import.

## Teach it

- Put `print("loading greetings...")` at the top of `greetings.py`, import it twice, and show it prints **once**. That's module caching.
- Run `who_am_i.py` directly, then import it from the REPL. Same file, different `__name__`.
- Show that the course's tests import every project's code. The guard is what makes that possible.
