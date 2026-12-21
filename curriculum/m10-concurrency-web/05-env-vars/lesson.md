---
title: Env vars & API keys
summary: "Keeping secrets out of code: `os.environ` and `os.getenv`, `.env` files with python-dotenv, failing fast on missing config, typed settings, and never logging a key."
runtime: browser
requires: [concurrency-web/http-requests, modules/environments-and-layout]
---

## The idea

Every AI app needs keys (`ANTHROPIC_API_KEY`, database URLs...). They live in **environment variables**, never in code or git:

```python
import os

key = os.environ["ANTHROPIC_API_KEY"]        # required: KeyError if missing
model = os.getenv("MODEL", "claude-sonnet-5-5")  # optional, with a default
debug = os.getenv("DEBUG", "0") in {"1", "true", "yes"}   # env values are ALWAYS strings
port = int(os.getenv("PORT", "8000"))
```

**`.env` files** hold them during development. `uv add python-dotenv`, then:

```python
from dotenv import load_dotenv
load_dotenv()          # reads .env into os.environ (real env vars win by default)
```

```text
# .env (add it to .gitignore!) and commit a .env.example with dummy values
ANTHROPIC_API_KEY=sk-ant-...
MODEL=claude-sonnet-5-5
DEBUG=true
```

**Load config once, at startup, into one typed object**, and fail immediately with a clear message if anything is missing. That beats a `KeyError` deep inside a request handler an hour later. In M12, `pydantic-settings` does this for you, with validation.

**Never print or log a key.** Mask it (`sk-a…9xyz`) when you need to show which one is loaded. If a key ever lands in git, **rotate it**: deleting the commit isn't enough, because bots scan GitHub for keys within minutes.

`uv run --env-file .env python app.py` also works, without any package.

## JS → Python

| JS (Node) | Python |
|---|---|
| `process.env.KEY` | `os.environ["KEY"]` (raises) / `os.getenv("KEY")` (None) |
| `process.env.PORT ?? "8000"` | `os.getenv("PORT", "8000")` |
| `import "dotenv/config"` | `from dotenv import load_dotenv; load_dotenv()` |
| `node --env-file=.env app.js` | `uv run --env-file .env python app.py` |
| `zod` env schema (`t3-env`) | a settings dataclass / `pydantic-settings` |
| `NEXT_PUBLIC_*` is visible to the browser | Python backends keep keys server-side. Never send them to the frontend. |

## Examples

[▶ examples/settings_demo.py](examples/settings_demo.py)

## Common mistakes

- **Committing `.env`.** Add it to `.gitignore` *before* the first commit, and commit a `.env.example` instead.
- **`if os.getenv("DEBUG"):`** is true for `"false"` and `"0"`, because any non-empty string is truthy. Parse booleans explicitly.
- **`os.getenv("PORT") + 1`** raises `TypeError`, because env values are strings. Convert them with `int(...)`.
- **Reading env vars all over the codebase.** Load them once into a settings object and pass that around.
- **Printing the config object** with the key inside. Mask secrets, or keep them out of `__repr__` (`field(repr=False)`).
- **Calling `load_dotenv()` after importing a module that already read `os.environ`.** Load it first thing.

## Teach it

- Run a script that needs `API_KEY` without setting it, and compare the crash from `os.environ[...]` with a friendly startup error.
- Show `bool("false")` and let the class guess first.
- Search GitHub for `"sk-" filename:.env` (without opening anything) to show how common leaked keys are. Then talk about rotating them.
