---
title: Multiple inheritance & MRO
summary: A class with several parents, the Method Resolution Order that decides who wins, cooperative `super()`, and mixins, the one form of multiple inheritance worth using often.
runtime: browser
originals: [oop__multipleInheritance.py]
requires: [oop/inheritance]
---

## The idea

Python allows several parents: `class Student(Family, School, Sports):`. When a name is looked up, Python follows the **MRO** (Method Resolution Order), a single list of classes it searches in order:

```python
Student.__mro__   # (Student, Family, School, Sports, object)
```

- **Left to right, children before parents, each class once.** (The algorithm is called C3 linearisation.)
- **`super()` means "the next class in the MRO"**, not "my parent". With cooperative classes (every `__init__` calls `super().__init__(**kwargs)`), one call reaches every class in the chain exactly once.
- The original code calls `School.__init__(self, ...)` and then each parent explicitly. That works for a flat case, but in diamond shapes it runs shared parents twice.
- **Mixins** are small classes that add one ability (`JsonMixin`, `ReprMixin`, `TimestampMixin`) and are combined with a real base: `class User(JsonMixin, Model)`. That's the most common, and least confusing, use of multiple inheritance.
- If you're fighting the MRO, switch to composition.

## JS → Python

| JS | Python |
|---|---|
| single `extends` only | `class C(A, B):` |
| mixins via `Object.assign(Proto, mixin)` or class-factory functions | mixin classes listed as parents |
| prototype chain | `__mro__` (one linear chain) |
| `super.method()` (the parent) | `super().method()` (the *next* class in the MRO) |

## Examples

[▶ examples/mro.py](examples/mro.py)

## Common mistakes

- **Mixing `super()` and explicit `Parent.__init__(self)` calls** gets some parents initialised twice, and others never.
- **Assuming `super()` means "the parent".** In multiple inheritance it may call a *sibling* class.
- **Order matters:** `class C(Base, Mixin)` lets `Base`'s methods win over the mixin's. Mixins usually go **first**.
- **An inconsistent MRO**, like `class C(A, B)` where B already subclasses A in the wrong order, gives `TypeError: Cannot create a consistent method resolution order`.

## Teach it

- Print `Student.__mro__` for the original `Student(Family, School, Sports)`, then swap the parent order and print it again.
- Build the diamond `A → B, C → D` with prints in every `__init__`. First call parents explicitly (A runs twice), then use cooperative `super()` (A runs once).
- Show a `ReprMixin` that gives any class a readable `repr()` from `vars(self)`. It's useful on day one.
