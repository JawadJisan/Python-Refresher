---
title: Class vs instance attributes
summary: Data shared by every object vs data owned by one, and the shared-mutable-list bug from the original shop code.
runtime: browser
originals: [classobj__shop.py, classobj__constructor.py]
requires: [oop/classes-and-objects]
---

## The idea

```python
class Shop:
    tax_rate = 0.05          # CLASS attribute: one value, shared by every Shop

    def __init__(self, buyer):
        self.buyer = buyer   # INSTANCE attribute: each object has its own
        self.cart = []       # each shop gets its OWN list
```

- **Lookup order:** `obj.name` checks the **instance** first, then the **class** (then the parent classes). That's why `shop.tax_rate` works.
- **Assigning through the instance** (`shop.tax_rate = 0.1`) creates a new instance attribute that hides the class one, for that object only.
- **Mutating a class attribute through the instance** (`self.cart.append(x)` when `cart` is defined on the class) changes the **one shared list**. Every shop then sees every item. That's the bug in the original `Shop` class.
- Good uses for class attributes are constants and defaults (`MIN_WITHDRAW = 100`, `species = "dog"`) and counters shared across instances (`Account.count += 1`, written through the **class** name).

## JS → Python

| JS | Python |
|---|---|
| `static taxRate = 0.05` | `tax_rate = 0.05` in the class body |
| `Shop.taxRate` | `Shop.tax_rate` (also readable as `self.tax_rate`) |
| `this.cart = []` in the constructor | `self.cart = []` in `__init__` |
| class fields `cart = []` (per instance!) | `cart = []` in the class body is **shared**, which is different from JS |

## Examples

[▶ examples/shared_cart.py](examples/shared_cart.py)

## Common mistakes

- **Mutable class attributes** (`cart = []`, `items = {}`) shared by accident. Create them in `__init__`.
- **`self.count += 1` to update a shared counter.** It reads the class value and then writes an *instance* attribute, so the class counter never changes. Write `Shop.count += 1` (or `type(self).count += 1`).
- **JS habit:** in JS, class fields create one copy per instance. In Python, class-body assignments are one copy, period.

## Teach it

- Run the original `classobj__shop.py`. Jawad's T-shirt shows up in Jisan's cart. Ask the room to explain why before showing the `Shopping` fix in the same file.
- Draw two boxes (instance and class) and an arrow for lookup order, then do `shop.tax_rate = 0.1` and draw the new box.
- An `id` counter that gives every object a unique number is the classic legitimate use of a class attribute.
