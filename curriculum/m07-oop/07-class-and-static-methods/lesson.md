---
title: Class & static methods
summary: "`@classmethod` for alternative constructors and class-wide state, `@staticmethod` for helpers that belong with the class, and when a plain function is better."
runtime: browser
requires: [oop/class-attributes]
---

## The idea

| Kind | First parameter | Use for |
|---|---|---|
| instance method | `self` (the object) | almost everything |
| `@classmethod` | `cls` (the class) | **alternative constructors** like `Date.from_string("2026-12-20")`, and class-wide state |
| `@staticmethod` | none | a helper that logically belongs to the class but needs neither `self` nor `cls` |

```python
class User:
    def __init__(self, name, email):
        self.name, self.email = name, email

    @classmethod
    def from_csv(cls, line):              # an alternative constructor
        name, email = line.split(",")
        return cls(name.strip(), email.strip())   # cls, not User: subclasses work too

    @staticmethod
    def is_valid_email(text):
        return "@" in text and "." in text.split("@")[-1]
```

- Return **`cls(...)`**, not the hard-coded class name, so `Admin.from_csv(...)` builds an `Admin`.
- The standard library is full of classmethod constructors: `dict.fromkeys`, `datetime.fromisoformat`, `int.from_bytes`, `Path.home`.
- A `@staticmethod` is basically a function that lives in the class's namespace. If it isn't tied to the class, a module-level function is fine and more Pythonic.

## JS → Python

| JS | Python |
|---|---|
| `static fromCsv(line) { return new this(...) }` | `@classmethod def from_csv(cls, line): return cls(...)` |
| `static isValid(x)` (no `this`) | `@staticmethod def is_valid(x):` |
| `Date.parse(...)` | `datetime.fromisoformat(...)` |
| constructor overloading (TS) | several `@classmethod` constructors |

## Examples

[▶ examples/constructors.py](examples/constructors.py)

## Common mistakes

- **Forgetting the decorator.** The method then receives the object as its first argument, and the parameter names lie.
- **Returning `User(...)` instead of `cls(...)`** in a classmethod. Subclasses then get the wrong type.
- **Static methods that use the class name everywhere** should be classmethods.
- **Putting every helper in a class "Java-style".** A module of functions is fine in Python.

## Teach it

- Build `Date.from_string("2026-12-20")` live, then show the standard library's `date.fromisoformat` does the same thing.
- Subclass `User` as `Admin` and call `Admin.from_csv`. Compare the version that hard-codes `User(...)`.
- Ask: "does this helper need the object? The class? Neither?" Then pick the decorator from the answer.
