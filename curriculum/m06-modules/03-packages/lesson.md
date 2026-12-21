---
title: Packages
summary: Folders of modules. `__init__.py`, absolute vs relative imports, re-exporting a clean public API, `__all__`, and loading modules by name with importlib.
runtime: browser
requires: [modules/your-own-modules]
---

## The idea

A **package** is a folder of modules with an `__init__.py`:

```text
shop/
├── main.py
└── store/
    ├── __init__.py      # runs on `import store`; defines what the package exposes
    ├── pricing.py
    └── cart.py
```

- **Absolute imports** name the full path from the project root: `from store.pricing import apply_discount`.
- **Relative imports** work only *inside* a package. They're relative to the current module: `from .pricing import apply_discount` (same package) or `from ..utils import x` (parent package).
- `__init__.py` usually **re-exports** the public API, so users write `from store import Cart` and never need to know the internal file layout:
  ```python
  # store/__init__.py
  from .cart import Cart, add_item
  from .pricing import apply_discount
  __all__ = ["Cart", "add_item", "apply_discount"]
  ```
- `__all__` lists the names that `from store import *` exports. It also documents the public API for readers and tools.
- A leading underscore (`_helper`) means "internal, don't import this from outside". It's a convention only; nothing enforces it.
- `importlib.import_module("store.pricing")` imports by **string**. That's how plugin systems, Django apps and FastAPI's `uvicorn main:app` find your code.

## JS → Python

| JS | Python |
|---|---|
| folder with `index.js` | folder with `__init__.py` |
| `export { Cart } from "./cart"` in index.js | `from .cart import Cart` in `__init__.py` |
| `import { Cart } from "./store"` | `from store import Cart` |
| `"exports"` field in package.json | `__all__` (plus convention) |
| `import("./plugins/" + name)` | `importlib.import_module(f"plugins.{name}")` |
| `_private` (convention) / `#private` | `_private` (convention only) |

## Examples

[▶ examples/shop/main.py](examples/shop/main.py)

## Common mistakes

- **Running a file inside a package directly** (`python store/cart.py`) when it uses relative imports gives `ImportError: attempted relative import with no known parent package`. Run it from the project root as a module: `python -m store.cart`.
- **Import cycles between submodules** (`cart` imports `pricing`, which imports `cart`). Move the shared code down a level.
- **Heavy work in `__init__.py`.** It runs on every `import store`, so keep it to imports.
- **Forgetting that `import store` doesn't import its submodules** unless `__init__.py` does. `store.pricing` raises AttributeError until something imports it.

## Teach it

- Grow the shop example on screen: start with one `shop.py`, split it into `pricing.py` and `cart.py`, then add `__init__.py` re-exports. The import line in `main.py` never changes.
- Compare `store/__init__.py` with an `index.js` barrel file. Students already know this pattern.
- Show `uvicorn main:app` in M12: it's `importlib.import_module("main").app` under the hood.
