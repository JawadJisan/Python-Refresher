---
title: Virtual environments & project layout
summary: venv, pip and uv in one picture. pyproject.toml, lockfiles, dependency groups, and a project layout that scales from a script to an API.
runtime: browser
requires: [modules/packages]
---

## The idea

Every project gets its **own isolated environment** (`.venv/`) holding its own Python packages, so project A's `fastapi 0.115` never fights project B's `0.99`.

| Job | Classic tools | uv (what this repo uses) |
|---|---|---|
| create the environment | `python -m venv .venv`, then activate it | automatic on the first `uv run` / `uv sync` |
| add a dependency | `pip install requests`, then edit requirements.txt | `uv add requests` (updates pyproject.toml and uv.lock) |
| dev-only dependency | `requirements-dev.txt` | `uv add --dev pytest` (or `--group web`) |
| install from the lockfile | `pip install -r requirements.txt` | `uv sync` |
| run in the environment | activate, then `python app.py` | `uv run app.py` |
| one-off tool | `pipx run ruff` | `uvx ruff` |

- **`pyproject.toml`** is the project manifest, like package.json: the name, Python version, dependencies, and tool config (ruff, pytest).
- **`uv.lock`** pins exact versions, like package-lock.json. Commit it. Never commit `.venv/`.
- `requirements.txt` is the older, still-common format: one requirement per line, like `requests>=2.31`.
- Check which interpreter you're running with `sys.executable`. You're in a venv when `sys.prefix != sys.base_prefix`.

**A layout that grows well:**

```text
my-api/
├── pyproject.toml
├── uv.lock
├── README.md
├── src/my_api/          # the importable package ("src layout")
│   ├── __init__.py
│   ├── main.py          # entry point: def main() + __main__ guard
│   └── models.py
└── tests/
    └── test_models.py
```

For scripts and small apps, a flat layout (`main.py` plus a package folder next to it) is fine. That's what the Banking project uses.

## JS → Python

| Node | Python |
|---|---|
| `package.json` | `pyproject.toml` |
| `package-lock.json` | `uv.lock` |
| `node_modules/` (per project) | `.venv/` (per project) |
| `npm install` | `uv sync` |
| `npm install axios` | `uv add httpx` |
| `npm install -D jest` | `uv add --dev pytest` |
| `npx eslint` | `uvx ruff` |
| `"scripts": {"start": ...}` | `[project.scripts]`, or just `uv run main.py` |
| nvm | `uv python install 3.14` |

## Examples

[▶ examples/where_am_i.py](examples/where_am_i.py)

## Common mistakes

- **`pip install` into the global Python** ends with "it works on my machine". Always work inside the project environment (`uv add`, `uv run`).
- **Committing `.venv/`.** It's huge and machine-specific. Add it to `.gitignore`.
- **Editing `uv.lock` by hand.** Change pyproject.toml, or run `uv add`/`uv remove`, and let uv regenerate the lock.
- **VS Code using the wrong interpreter**, so imports are underlined in red. Use "Python: Select Interpreter" and pick `.venv`.
- **A `tests/` folder that can't import your package.** Configure `pythonpath` in pytest (as this repo does) or use the src layout with an installed package.

## Teach it

- Live: `uv init demo`, `uv add httpx`, `cat pyproject.toml`, then `uv run python -c "import httpx; print(httpx.__version__)"`. That's the whole flow in 60 seconds.
- Map every file to its npm twin on the board. The concepts are identical, only the names change.
- Open this repo's own `pyproject.toml` and walk through the dependency groups (`dev`, `web`, `gui`) and the tool settings.
