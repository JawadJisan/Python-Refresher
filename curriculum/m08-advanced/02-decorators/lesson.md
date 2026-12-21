---
title: Decorators
summary: Functions that wrap functions. `@timer`, `@retry(3)`, `functools.wraps`, and how FastAPI's `@app.get("/")` works under the hood.
runtime: browser
requires: [functions/scope, functions/args-kwargs, functions/lambdas]
demo: decorator
---

## The idea

A **decorator** takes a function and returns a replacement, usually a wrapper that adds behaviour before or after calling the original:

```python
import functools

def shout(func):
    @functools.wraps(func)                 # keep func's name and docstring
    def wrapper(*args, **kwargs):          # accept anything...
        result = func(*args, **kwargs)     # ...call the original...
        return result.upper()              # ...and change the result
    return wrapper

@shout                                     # same as: greet = shout(greet)
def greet(name):
    return f"hello {name}"

greet("ada")   # "HELLO ADA"
```

It's built from things you already know: functions are values (M5), `*args, **kwargs` pass-through (M5) and closures (M5 scope).

- **Decorators with arguments** (`@retry(times=3)`) add one more layer. `retry(3)` *returns* the actual decorator.
- **Always use `@functools.wraps(func)`.** Otherwise the wrapped function's `__name__` becomes `"wrapper"`, which breaks debugging, logs and FastAPI route names.
- Stacked decorators apply bottom-up: `@a @b def f` is `a(b(f))`.
- Built-in and library decorators you've already used or will use: `@property`, `@classmethod`, `@dataclass`, `@functools.cache`, `@pytest.fixture`, `@app.get("/")` (FastAPI registers the function as a route handler).

## JS → Python

| JS / TS | Python |
|---|---|
| higher-order function `withLogging(fn)` | the same thing; `@` is just syntax for `f = deco(f)` |
| TS/Babel `@decorator` (classes and methods) | `@decorator` on any function or class |
| `(...args) => fn(...args)` | `def wrapper(*args, **kwargs): return fn(*args, **kwargs)` |
| lodash `memoize` | `@functools.cache` / `@lru_cache(maxsize=128)` |
| Express `app.get("/", handler)` | FastAPI `@app.get("/")` above the handler |

## Examples

[▶ examples/decorators.py](examples/decorators.py)

## Common mistakes

- **Forgetting to return the wrapper**, or to return `func(...)`'s result inside it. The decorated function then returns `None`.
- **Calling the function in the decorator:** `return wrapper()` instead of `return wrapper`.
- **`@retry` vs `@retry()`.** A decorator factory has to be called. `@retry` passes your function in as `times`.
- **No `functools.wraps`**, so `__name__`, `__doc__` and the signature are lost.
- **Hard-coding the signature** (`def wrapper(x)`) instead of `*args, **kwargs`, so the decorator only fits one function shape.

## Teach it

- Write `@timer` together: three lines around `time.perf_counter()`. Students instantly see the "wrap" idea.
- Desugar it live: delete `@timer` and write `slow = timer(slow)`. Same result.
- Show `print(greet.__name__)` with and without `@functools.wraps`. Then explain why FastAPI cares.
