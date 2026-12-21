---
title: Classes & objects
summary: "`class`, `__init__`, `self`, attributes and methods. Python's take on the JS class, without `new` and without `this` magic."
runtime: browser
originals: [classobj__phone.py, classobj__constructor.py, classobj__methods.py, oop__gadget.py]
requires: [functions/def-and-return, collections/dictionaries]
---

## The idea

```python
class Phone:
    def __init__(self, brand, price, owner):   # the constructor
        self.brand = brand                      # instance attributes live on self
        self.price = price
        self.owner = owner

    def send_sms(self, number, text):           # a method: first parameter is self
        return f"{self.brand} -> {number}: {text}"

my_phone = Phone("Apple", 100_000, "Jawad")     # no `new`
my_phone.send_sms("017...", "hi")               # Python passes my_phone as self
```

- **`__init__`** runs when you create an object. It *initialises* the object; it doesn't build or return it.
- **`self` is explicit.** It's the first parameter of every regular method, and Python fills it in with the object the method was called on: `my_phone.send_sms(...)` is really `Phone.send_sms(my_phone, ...)`. The name `self` is a convention, but always use it.
- Attributes are created by **assigning** them (`self.x = ...`). There are no field declarations, and you can add attributes at any time (better not to, outside `__init__`).
- `print(my_phone)` shows `<__main__.Phone object at 0x...>` until you define `__repr__` (lesson 8).
- Naming: classes use `CapWords` (`ShoppingCart`); methods and attributes use `snake_case` (`send_sms`, not `sendSms`).
- Use a class when **data and the behaviour that changes it** belong together, like a bank account and its deposit and withdraw methods. For plain data, a dict or a dataclass (lesson 9) is often enough.

## JS → Python

| JS | Python |
|---|---|
| `class Phone { constructor(brand) { this.brand = brand } }` | `class Phone:` / `def __init__(self, brand): self.brand = brand` |
| `new Phone("Apple")` | `Phone("Apple")` |
| `this` (implicit, rebinds in callbacks) | `self` (an explicit parameter, never rebinds) |
| `sendSms(n) { ... }` | `def send_sms(self, n): ...` |
| `obj.method.bind(obj)` | not needed: `obj.method` is already bound |
| `instanceof` | `isinstance(obj, Phone)` |
| `toString()` | `__str__` / `__repr__` |

## Examples

[▶ examples/phone.py](examples/phone.py)

## Common mistakes

- **Forgetting `self` in the method definition** (`def call():`) gives `TypeError: call() takes 0 positional arguments but 1 was given`, because Python passed the object.
- **Forgetting `self.` inside a method:** `brand` instead of `self.brand` is a NameError, or it silently reads a global.
- **Writing `Phone.call()` instead of `my_phone.call()`** means there's no object to bind, so `self` is missing.
- **Misspelling `__init__`** as `__int__` or `_init_`. Python won't complain, the constructor just never runs, and then you get `TypeError: Phone() takes no arguments`.
- **Returning a value from `__init__`** raises TypeError. It must return None.

## Teach it

- Run `classobj__phone.py` from the originals. It's a class with only class-level data, and printing the object shows the ugly default repr. Then add `__init__` and compare.
- Show `Phone.send_sms(my_phone, "x", "y")` and `my_phone.send_sms("x", "y")` side by side. That one demo explains `self` completely.
- Ask: "what's the JS `this` bug Python can't have?" Callbacks losing `this`. Python methods stay bound.
