---
title: Imports & the standard library
summary: "`import x`, `from x import y`, aliases, and why `from x import *` bites. Plus a tour of the batteries: math, random, datetime, statistics, json."
runtime: browser
originals: [basics__builtInModules.py, basics__builtInFn.py, basics__autoType.py]
requires: [functions/def-and-return]
---

## The idea

A **module** is just a `.py` file. Importing it runs it once and gives you its names.

| Style | Use |
|---|---|
| `import math` | `math.sqrt(2)`: clearest, because you see where each name comes from |
| `from math import sqrt, pi` | `sqrt(2)`: short, fine for a few well-known names |
| `import datetime as dt` / `from x import y as z` | aliases for long names or clashes (`import numpy as np`) |
| `from math import *` | **avoid**: dumps every name in and silently shadows yours |

- **Built-ins** need no import: `len`, `max`, `print`, `sorted`, `open`, and so on.
- The **standard library** ships with Python ("batteries included"): `math`, `random`, `statistics`, `datetime`, `json`, `pathlib`, `collections`, `itertools`, `re`, `csv`, `os`, `sys`, `time`, `secrets`, `uuid`.
- **Third-party** packages, like `requests`, `pyautogui` and `fastapi`, have to be installed first with `uv add name` (lesson 4).
- Imports go at the **top** of the file, in three groups (standard library, third party, your own) separated by blank lines. `ruff check --select I --fix` sorts them for you.
- A module is imported **once per process**. Importing it again reuses the cached module from `sys.modules`.

## JS → Python

| JS | Python |
|---|---|
| `import fs from "fs"` | `import os` |
| `import { readFile } from "fs"` | `from os import path` |
| `import * as path from "path"` | `import os.path as path` |
| `import { x as y } from "./m"` | `from m import x as y` |
| `require("./util")` | `import util` (a sibling `util.py`) |
| npm package | PyPI package, installed with `uv add` |
| `Math.ceil`, `Math.PI` | `math.ceil`, `math.pi` (needs `import math`) |

## Examples

[▶ examples/stdlib_tour.py](examples/stdlib_tour.py)

[▶ examples/star_import_trap.py](examples/star_import_trap.py)

## Common mistakes

- **`from datetime import *` and then `datetime.day`.** That prints `<attribute 'day' of 'datetime.date' objects>`, not today's day, because `datetime` here is the **class**. You want `datetime.now().day`.
- **`from random import *` and `from math import *`** together let later names silently replace earlier ones. Being explicit avoids that.
- **Naming your file after a module**, like `random.py` or `math.py`. `import random` then imports **your file**, and you get `AttributeError: module 'random' has no attribute 'randint'`.
- **`ModuleNotFoundError: No module named 'pyautogui'`.** It's third-party: `uv add pyautogui`. The original `autoType.py` also had a stray `hello world` line, a SyntaxError (see M0).
- **Circular imports** (`a` imports `b`, which imports `a`). Move the shared code into a third module.

## Teach it

- Run the original `builtInModules.py` and ask: "what is `datetime.day`?" The star import hides where names came from.
- Create a `random.py` in a scratch folder and watch `import random` break. Every Python developer does this once.
- Show `python -c "import this"` (the Zen of Python) and `help("modules")` to list what's installed.
