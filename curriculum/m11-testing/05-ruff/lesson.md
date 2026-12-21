---
title: Linting & formatting with Ruff
summary: "Ruff is ESLint and Prettier for Python in one fast tool: `ruff check` finds bugs and old-style code, `--fix` repairs most of it, `ruff format` ends style debates. Configured in `pyproject.toml` and run in CI. Runs locally (Ruff isn't available in the browser); the exercises run anywhere."
runtime: local
exercise_runtime: browser
requires: [modules/environments-and-layout, advanced/type-hints, testing/debugging]
map_example: examples/clean.py
---

## The idea

A **linter** reads your code without running it and flags likely bugs and outdated patterns. A **formatter** rewrites layout (spacing, quotes, line breaks) so nobody argues about it. Ruff does both, in milliseconds, and replaces a pile of older tools (flake8, isort, pyupgrade, black).

```bash
uv add --dev ruff
uv run ruff check .            # report problems
uv run ruff check . --fix      # fix the safe ones automatically
uv run ruff format .           # reformat every file
uv run ruff rule F401          # explain a rule
```

Each finding has a **rule code**. The prefix says which family it's from:

| Prefix | From | Catches |
|---|---|---|
| `F` | Pyflakes | unused imports/variables (`F401`, `F841`), undefined names |
| `E` / `W` | pycodestyle | style errors, `== None` (`E711`), bare `except:` (`E722`), long lines |
| `I` | isort | import order |
| `B` | flake8-bugbear | real bugs: mutable defaults (`B006`), `except Exception: pass` habits |
| `UP` | pyupgrade | old syntax: `List[str]` → `list[str]`, `%` → f-strings |
| `SIM` | flake8-simplify | needlessly long code |
| `A` | flake8-builtins | names that shadow built-ins (`list = ...`) |

**Configure it once in `pyproject.toml`** (this repo's own config is a working example):

```toml
[tool.ruff]
line-length = 100
target-version = "py314"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B", "UP"]

[tool.ruff.lint.per-file-ignores]
"tests/**" = ["E501"]
```

- **Silence one line on purpose** with `# noqa: E501`, always naming the rule. A bare `# noqa` hides everything, including the next real bug.
- **Run it everywhere:** in your editor (the Ruff extension for VS Code shows problems as you type and formats on save), and in CI, so nothing unlinted is merged. This repo's `.github/workflows/ci.yml` runs `ruff check` and `ruff format --check` on every push.
- **Type checkers come next.** `mypy`, `pyright` or `ty` read your type hints (M8) and catch `None` where a `str` was expected. Ruff doesn't check types.

The exercises give you files with real Ruff findings to clean up. Run Ruff on them locally if you can (`uv run ruff check exercises --isolated --select E,F,B,UP`). Their tests also check the cleanup with Python's `ast` module, so they run in the browser too.

## JS → Python

| JS / TS | Python |
|---|---|
| ESLint | `ruff check` |
| `eslint --fix` | `ruff check --fix` |
| Prettier | `ruff format` |
| `.eslintrc` / `eslint.config.js` | `[tool.ruff]` in `pyproject.toml` |
| `// eslint-disable-next-line no-unused-vars` | `# noqa: F841` on that line |
| `no-unused-vars` | `F401` (imports), `F841` (variables) |
| `tsc --noEmit` | `mypy` / `pyright` / `ty` |

## Examples

[▶ examples/messy.py](examples/messy.py)

[▶ examples/clean.py](examples/clean.py)

Run `uv run ruff check curriculum/m11-testing/05-ruff/examples/messy.py --isolated --select E,F,B,UP` to see the findings, then compare with `clean.py`.

## Common mistakes

- **A bare `# noqa`.** Name the rule: `# noqa: E501`.
- **Turning on `--fix` for unsafe rules without reading the diff.** Safe fixes are fine; check the rest.
- **Ignoring a rule everywhere because of one file.** Use `per-file-ignores`.
- **Fixing lint by hand when `--fix` would do it.** Let the tool do the boring part.
- **Format wars in code review.** Run `ruff format` in CI with `--check` and stop discussing commas.
- **Thinking "Ruff is clean" means "correct".** Linters find patterns, not logic bugs. Tests still matter.

## Teach it

- Run `ruff check` on a student's M5 code live. Usually there's an unused import and a mutable default in there.
- Show `--fix` and `ruff format` on `messy.py`, then the `git diff`.
- Pick three rule codes and have students explain them with `ruff rule CODE`.
