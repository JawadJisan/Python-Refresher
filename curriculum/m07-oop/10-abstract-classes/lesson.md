---
title: Abstract base classes
summary: "`ABC` and `@abstractmethod` define a contract that every subclass must fill in. That turns \"forgot to override\" bugs into an immediate error."
runtime: browser
originals: [oop__abstract.py, oop__polymorphism.py, oop__fleetManagement.py]
requires: [oop/polymorphism-and-duck-typing]
---

## The idea

```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount): ...              # every subclass MUST implement this

    def receipt(self, amount):              # concrete methods are allowed too
        return f"Paid {amount} with {type(self).__name__}: {self.pay(amount)}"

class Card(PaymentMethod):
    def pay(self, amount):
        return "card charged"

PaymentMethod()   # TypeError: Can't instantiate abstract class PaymentMethod ...
```

- A class with any `@abstractmethod` **can't be instantiated**, and neither can a subclass that hasn't implemented them all. The error happens when the object is **created**, not later when the method is called.
- Abstract methods can have a body (a default that subclasses reach via `super()`), but they still must be overridden.
- An ABC is a **nominal** contract (you inherit from it). A `Protocol` (lesson 6) is **structural** (you just match it). Use an ABC when you own the hierarchy and want shared code; use a Protocol to describe "anything with these methods".
- This is the **template method** pattern: a concrete method in the base (`receipt`) calls the abstract steps (`pay`) that each subclass fills in.
- The standard library uses ABCs everywhere. `collections.abc.Mapping`, `Iterable` and `Sequence` let `isinstance(x, Iterable)` work.

## JS → Python

| TS | Python |
|---|---|
| `abstract class Shape` | `class Shape(ABC):` |
| `abstract area(): number` | `@abstractmethod def area(self): ...` |
| `new Shape()` is a compile error | `Shape()` raises TypeError at runtime |
| `interface` | `typing.Protocol` (structural) |
| `implements` | inherit from the ABC |

## Examples

[▶ examples/payments.py](examples/payments.py)

## Common mistakes

- **Forgetting to inherit from `ABC`.** `@abstractmethod` then does nothing, and the class can be instantiated.
- **A typo in the override name** (`def pai(self, ...)`) leaves `pay` unimplemented. With an ABC you find out immediately, which is the point.
- **An override with the wrong signature.** Python checks only that the name exists, not the parameters.
- **Overusing ABCs.** For simple duck typing, a Protocol or no base class at all is fine.

## Teach it

- Run the original `oop__abstract.py`, then delete `Monkey.move` and run again: TypeError before anything happens.
- Contrast with the `Goat` from the polymorphism lesson. It silently used the parent's sound. Make `Animal` abstract and the Goat bug becomes impossible.
- The original `fleetManagement.py` sketches empty classes (`Counter`, `Supervisor`). Ask the class which ones deserve an abstract base, and what its contract would be.
