---
title: Polymorphism & duck typing
summary: One call, many behaviours. Overridden methods, "if it quacks like a duck", Protocols for type checkers, and asking forgiveness instead of permission.
runtime: browser
originals: [oop__polymorphism.py, oop__gadget.py]
requires: [oop/inheritance]
---

## The idea

**Polymorphism** means the same method call does the right thing for each type:

```python
for animal in [Cat("Tom"), Dog("Rex")]:
    print(animal.make_sound())        # each class answers in its own way
```

In Python you don't even need a shared parent. **Duck typing**: if an object has the method you call, it works. `Laptop` and `Phone` from the original `gadget.py` share no base class, yet both have `run()`, so a loop can call `run()` on either.

- Write code against **behaviour** ("anything with `.area()`"), not against concrete classes. Avoid `if type(x) == Circle: ... elif type(x) == Square: ...` chains.
- **EAFP** ("easier to ask forgiveness than permission") is Python's style: call it, and catch the exception if it's not supported. The alternative, LBYL ("look before you leap"), means `if hasattr(x, "area")`.
- Built-ins are duck-typed too. `len()` works on anything with `__len__`, and `for` works on anything iterable (M8).
- For editor and type-checker support, describe the duck with `typing.Protocol`. That's structural typing, like a TypeScript interface, and nothing has to inherit from it.

## JS → Python

| JS / TS | Python |
|---|---|
| any object with `.render()` works | same: duck typing |
| `interface Shape { area(): number }` (structural) | `class Shape(Protocol): def area(self) -> float: ...` |
| `typeof x.area === "function"` | `hasattr(x, "area")` / `callable(getattr(x, "area", None))` |
| `try { x.area() } catch {}` | `try: x.area()` / `except AttributeError:` (EAFP) |

## Examples

[▶ examples/duck.py](examples/duck.py)

## Common mistakes

- **Type-checking chains** (`if isinstance(s, Circle) ... elif isinstance(s, Rect)`) that need editing for every new class. Put the behaviour in each class instead.
- **A subclass that forgets to override.** The original `Goat` inherits `Animal.makeSound` and prints the generic sound. An abstract base (lesson 10) catches this.
- **Catching too broadly in EAFP.** `except Exception:` hides real bugs inside the method. Catch the specific `AttributeError` or `TypeError`.
- **Overrides with a different signature** (`area(self, units)` in one class, `area(self)` in another) break the shared call.

## Teach it

- Run the original `oop__polymorphism.py`: `Cat`, `Dog` and `Goat` in one loop. Ask why the Goat says "Animal making some sound".
- Put a `Laptop`, a `Phone` and a `str` in one list and call `.run()` on each. The string fails. Then catch it with EAFP.
- Show `len()` on a list, a str, a dict and your own class with `__len__`. Duck typing has been in the language from the start.
