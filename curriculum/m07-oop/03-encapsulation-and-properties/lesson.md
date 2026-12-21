---
title: Encapsulation & @property
summary: Public, `_protected` and `__private` by convention and name-mangling, plus `@property` for computed and validated attributes.
runtime: browser
originals: [oop__encapsulation.py, classobj__bank.py]
requires: [oop/classes-and-objects]
---

## The idea

Python has **no access modifiers**. It has conventions:

| Name | Meaning | Enforced? |
|---|---|---|
| `balance` | public: use it freely | no |
| `_branch` | "internal, please don't touch from outside" | no, it's a convention (and linters warn) |
| `__balance` | name-mangled to `_Bank__balance`, to avoid clashes in subclasses | only loosely: `obj._Bank__balance` still works |

The Pythonic way to protect data is **`@property`**. Start with a plain attribute, and when you later need validation or a computed value, swap it for a property. The callers' code (`acct.balance`) never changes:

```python
class Account:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):               # read: acct.balance (no parentheses)
        return self._balance

    @balance.setter
    def balance(self, value):        # write: acct.balance = 50
        if value < 0:
            raise ValueError("balance can't be negative")
        self._balance = value
```

- A property **without a setter is read-only**. Assigning to it raises `AttributeError`.
- **Computed properties** like `full_name` and `area` look like data but are calculated on every access.
- Don't write Java-style `get_balance()` / `set_balance()` pairs. Use plain attributes, and properties when needed.

## JS → Python

| JS | Python |
|---|---|
| `#balance` (truly private) | `_balance` (convention) or `__balance` (name-mangled) |
| `get balance() { ... }` | `@property def balance(self): ...` |
| `set balance(v) { ... }` | `@balance.setter def balance(self, v): ...` |
| `Object.freeze` / readonly | a property without a setter |
| TypeScript `private` | no equivalent; convention only |

## Examples

[▶ examples/bank_account.py](examples/bank_account.py)

## Common mistakes

- **Infinite recursion in a setter:** `self.balance = value` inside the `balance` setter calls itself. Store the value in `self._balance`.
- **Calling a property like a method:** `acct.balance()` gives `TypeError: 'int' object is not callable`.
- **Thinking `__x` is secure.** It's name-mangling for avoiding clashes. Anyone can still read `obj._Class__x`.
- **The original `self.____balance += amount`** (four underscores) is a typo that raises AttributeError. Using a property and one name for storage avoids that.

## Teach it

- Run `oop__encapsulation.py` and print `rafsan._Bank__balance`. Show the class that Python's "private" is only a convention.
- Convert a public `balance` attribute to a property with validation live. The test code that uses `acct.balance` doesn't change, and that's the point.
- Compare with JS `#private` fields: JS enforces it, Python trusts you ("we're all consenting adults").
