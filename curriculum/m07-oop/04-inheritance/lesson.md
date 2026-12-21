---
title: Inheritance & super()
summary: Child classes that reuse and extend a parent. Overriding, `super().__init__`, multi-level chains, and `isinstance`/`issubclass`.
runtime: browser
originals: [oop__Inheritance.py, oop__multiLevelInheritance.py]
requires: [oop/classes-and-objects]
---

## The idea

```python
class Gadget:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def run(self):
        return f"Running {self.brand}"

class Phone(Gadget):                       # Phone IS A Gadget
    def __init__(self, brand, price, dual_sim):
        super().__init__(brand, price)     # let the parent set up its part
        self.dual_sim = dual_sim           # then add the child's own data

    def run(self):                          # override
        return super().run() + " (phone)"  # ...and extend the parent's version
```

- A child **inherits** every attribute and method of its parent and can **override** any of them.
- **`super()`** reaches the parent's version. Call `super().__init__(...)` in the child's `__init__`, or the parent's attributes never get set.
- Chains can be deep (`Vehicle → Bus → ACBus`). Each level calls `super()` and handles only its own additions.
- `isinstance(phone, Gadget)` is True for subclasses too. `issubclass(Phone, Gadget)` is True. Every class ultimately inherits from `object`.
- Use inheritance for a real **"is a"** relationship. For **"has a"** (a car *has an* engine), store an object in an attribute instead. That's **composition**, and it's usually the better default.

## JS → Python

| JS | Python |
|---|---|
| `class Phone extends Gadget` | `class Phone(Gadget):` |
| `super(brand, price)` in the constructor | `super().__init__(brand, price)` |
| `super.run()` | `super().run()` |
| must call `super()` before using `this` | can set `self.x` before or after `super().__init__` |
| `obj instanceof Gadget` | `isinstance(obj, Gadget)` |

## Examples

[▶ examples/vehicles.py](examples/vehicles.py)

## Common mistakes

- **Forgetting `super().__init__(...)`.** Then the parent's attributes don't exist, and you get `AttributeError: 'Phone' object has no attribute 'brand'`.
- **Passing `self` to super:** `super().__init__(self, brand)` sends `self` twice.
- **An override that does nothing new**, like `def __repr__(self): return super().__repr__()` in the original. Delete it; inheritance already gives you the parent's version.
- **Deep hierarchies for code reuse alone.** If the child isn't really a kind of the parent, use composition.

## Teach it

- Walk the original multi-level chain `Vehicle → Bus → ACBus`. At each level, ask "what does this class add?" Then delete the empty overrides and show nothing breaks.
- Show what happens when you remove `super().__init__` from `Phone`: an AttributeError on `brand`.
- "Is a" vs "has a": students sort `Car/Engine`, `Admin/User` and `Order/LineItem` into inheritance or composition.
