---
title: Type hints
summary: TypeScript-style annotations for Python. Built-in generics, `X | None`, TypedDict, Literal, Callable, generics with `[T]`, and why hints don't run but still matter (editors, mypy/pyright, FastAPI, Pydantic).
runtime: browser
requires: [functions/arguments, oop/classes-and-objects]
---

## The idea

```python
def greet(name: str, times: int = 1) -> str:
    return ", ".join([f"hi {name}"] * times)

scores: dict[str, list[int]] = {}
maybe: int | None = None
```

- **Hints are not enforced** when the code runs. `greet(42)` still executes. They're checked by **tools**:
  - your editor's autocomplete and red squiggles
  - `mypy` or `pyright` in CI
  - libraries that read them at runtime: FastAPI turns them into request validation, Pydantic and dataclasses into fields
- Use built-in generics: `list[int]`, `dict[str, float]`, `tuple[int, str]`, `set[str]`. The `typing.List` style is outdated.
- `X | None` means "X or None", like `?:` in TS. `Optional[X]` is the older spelling.
- From `typing`:

  | Tool | What it describes |
  |---|---|
  | `Literal["GET", "POST"]` | a fixed set of string values |
  | `TypedDict` | the shape of a JSON-ish dict |
  | `Callable[[int], str]` | a function type |
  | `Any` | the escape hatch |
  | `Protocol` | structural typing (M7) |
  | `TypeAlias` / `type UserId = int` | a name for a type |

- Generics use PEP 695 syntax: `def first[T](items: list[T]) -> T | None:` and `class Box[T]:`.
- Read hints at runtime with `typing.get_type_hints(func)` or `inspect.signature(func)`. This is exactly how FastAPI works.

## JS → Python

| TypeScript | Python |
|---|---|
| `name: string` | `name: str` |
| `number` | `int` / `float` |
| `string[]` / `Array<string>` | `list[str]` |
| `Record<string, number>` | `dict[str, int]` |
| `[number, string]` | `tuple[int, str]` |
| `x?: number` / `number \| undefined` | `x: int \| None = None` |
| `"GET" \| "POST"` | `Literal["GET", "POST"]` |
| `interface User { name: string }` | `class User(TypedDict): name: str` |
| `(x: number) => string` | `Callable[[int], str]` |
| `function first<T>(xs: T[]): T` | `def first[T](xs: list[T]) -> T:` |
| `tsc` | `mypy` / `pyright` |

## Examples

[▶ examples/hints.py](examples/hints.py)

## Common mistakes

- **Expecting hints to raise errors at runtime.** They don't. Run a type checker, or validate with Pydantic.
- **`def f(x: list = [])`.** The hint doesn't fix the mutable-default bug (M5).
- **`Optional[int]` without a `None` default** still means the argument is required. It just *may* be None.
- **Old `from typing import List, Dict`** in new code. Use `list` and `dict`.
- **Over-annotating locals.** Annotate function signatures and public data; let inference handle the rest.

## Teach it

- Add hints to a function from M5 and show the editor catching `greet(42)` before running anything. Then show Python happily running it anyway.
- Translate a TS interface for an API response into a `TypedDict` side by side.
- Preview M12: print `get_type_hints(handler)` and explain that FastAPI reads exactly this to validate requests.
