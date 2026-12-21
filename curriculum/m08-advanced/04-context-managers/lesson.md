---
title: Context managers (with)
summary: "`with` guarantees cleanup: files closed, locks released, transactions rolled back. Write your own with `__enter__`/`__exit__` or `@contextmanager`."
runtime: browser
requires: [advanced/exceptions, advanced/iterators-and-generators]
---

## The idea

```python
with open("notes.txt", encoding="utf-8") as f:   # setup
    data = f.read()                              # your code
# the file is closed here, even if read() raised an exception
```

`with` calls `__enter__` on the way in (its return value becomes the `as` name) and **always** calls `__exit__` on the way out, for a normal exit, a `return`, a `break` or an exception. It's `try/finally` packaged up for reuse.

- Everywhere you'll meet them:
  - `open(...)` for files (M9)
  - `threading.Lock()` (M10)
  - `httpx.Client()` and DB sessions/transactions
  - `pytest.raises(...)` (you've used this in tests!)
  - `decimal.localcontext()`
- **Write your own the easy way** with `contextlib.contextmanager`. Code before `yield` is setup, the yielded value is the `as` target, and code after `yield` is cleanup. Put the cleanup in a `finally:` so it runs on errors too.
- **The class way** is `__enter__(self)` plus `__exit__(self, exc_type, exc, tb)`. If `__exit__` returns True, the exception is **suppressed**. Do that rarely and deliberately.
- `contextlib` also gives you `suppress(FileNotFoundError)`, `redirect_stdout`, and `ExitStack` for a dynamic number of resources.
- Several at once: `with open(a) as src, open(b, "w") as dst:`.

## JS → Python

| JS / TS | Python |
|---|---|
| `try { ... } finally { file.close() }` | `with open(...) as f:` |
| `using res = getResource()` (TS 5.2 explicit resource management) | `with get_resource() as res:` |
| `[Symbol.dispose]()` | `__exit__` |
| `await using` | `async with` (M10) |

## Examples

[▶ examples/managers.py](examples/managers.py)

## Common mistakes

- **`f = open(...)` without `with`.** If an exception happens before `f.close()`, the file stays open (and on Windows, locked).
- **A `@contextmanager` without `try/finally` around the `yield`.** Cleanup is skipped when the body raises.
- **Using the resource after the block** (`f.read()` after `with` ends) raises `ValueError: I/O operation on closed file`.
- **Returning True from `__exit__` by accident**, which silently swallows every exception.

## Teach it

- Show `pytest.raises` again: "you've been using a context manager all along". Then write a mini `raises()` yourself.
- Build `timer()` with `@contextmanager` in five lines, then the same thing as a class. Compare.
- Raise inside a `with` block and show the cleanup still printing. That's the guarantee you're buying.
