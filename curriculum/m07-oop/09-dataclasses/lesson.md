---
title: Dataclasses
summary: "`@dataclass` writes `__init__`, `__repr__` and `__eq__` for you. Defaults, `field(default_factory=list)`, frozen value objects, ordering and `__post_init__` validation."
runtime: browser
originals: [classobj__school.py]
requires: [oop/magic-methods]
---

## The idea

Most classes in real code are mainly **data**. `@dataclass` generates the boilerplate from type-annotated fields:

```python
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    level: int
    id: int = 0                                          # a default
    subjects: list[str] = field(default_factory=list)    # a NEW list per object
```

You get `__init__(name, level, id=0, subjects=...)`, a readable `__repr__` (`Student(name='Alia', level=10, id=0, subjects=[])`) and a field-by-field `__eq__`, all for free.

- Options include `@dataclass(frozen=True)` for immutable objects that are hashable and usable as dict keys, `order=True` to compare and sort by fields in order, and `slots=True`, which uses less memory and catches attribute typos.
- **`__post_init__`** runs after the generated `__init__`. Use it for validation and derived fields.
- Mutable defaults must use `field(default_factory=list)`. A plain `= []` raises a ValueError at class creation. Python protects you here, unlike with function defaults!
- Helpers: `asdict(obj)` converts to a dict (handy for JSON), and `replace(obj, level=11)` makes a modified copy.
- Type hints are **not enforced at runtime**. `Student("Alia", "ten")` is accepted. Use Pydantic (M12) when you need validation of external data.

## JS → Python

| JS / TS | Python |
|---|---|
| `class Student { constructor(public name: string, public level: number) {} }` | `@dataclass class Student: name: str; level: int` |
| `{ ...student, level: 11 }` | `replace(student, level=11)` |
| `Object.freeze(obj)` | `@dataclass(frozen=True)` |
| `JSON.stringify(obj)` | `json.dumps(asdict(obj))` |
| zod / class-validator | `__post_init__` checks, or Pydantic (M12) |

## Examples

[▶ examples/students.py](examples/students.py)

## Common mistakes

- **A field without a default after one with a default** is a TypeError at class creation (the same rule as function parameters).
- **`subjects: list = []`** raises `ValueError: mutable default <class 'list'> for field subjects is not allowed`. Use `field(default_factory=list)`.
- **Forgetting the annotation.** `level = 1` without `: int` is a plain class attribute, not a field.
- **Expecting type checking at runtime.** Hints document intent, and tools like mypy and pyright check them, but Python doesn't.

## Teach it

- Rewrite the original `Student` and `Teacher` classes from `classobj__school.py` as dataclasses. The same behaviour in a third of the lines.
- Show the generated constructor with `inspect.signature(Student)`.
- Compare with a TypeScript parameter-properties constructor. Students recognise the shape immediately.
