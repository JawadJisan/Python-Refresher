---
title: Dictionaries
summary: Python's objects-as-data. `.get()` instead of `undefined`, `.items()` for looping, merging with `|`, and keys that can be any immutable value.
runtime: browser
originals: [basics__dictionary.py]
requires: [collections/lists]
---

## The idea

A **dict** maps keys to values: `person = {"name": "Ada", "age": 36}`. It keeps **insertion order** (since Python 3.7).

| Do | Code |
|---|---|
| read (KeyError if missing) | `person["name"]` |
| read with a default | `person.get("email")` → `None`, `person.get("email", "-")` |
| add / update | `person["email"] = "a@x.io"` |
| delete | `del person["age"]` or `person.pop("age", None)` |
| check a key | `"age" in person` |
| loop | `for key in d`, `for value in d.values()`, `for key, value in d.items()` |
| merge (new dict) | `d1 \| d2` (right wins), or `{**d1, **d2}` |
| merge into | `d1.update(d2)` or `d1 \|= d2` |
| get or create | `d.setdefault(key, [])` returns the existing value, or inserts and returns the default |

- Keys must be **hashable**: str, int, float, tuple, frozenset and so on. Values can be anything.
- There's no dot access. `person.name` is an AttributeError, so use `person["name"]` (or a dataclass in M7).
- `d.keys()`, `d.values()` and `d.items()` are live **views**. Wrap them in `list()` if you need a list.

## JS → Python

| JS | Python |
|---|---|
| `obj.name` / `obj["name"]` | `d["name"]` |
| `obj.missing` → `undefined` | `d["missing"]` → **KeyError**; use `d.get("missing")` |
| `obj.x ?? 0` | `d.get("x", 0)` |
| `"k" in obj` / `obj.hasOwnProperty("k")` | `"k" in d` |
| `delete obj.k` | `del d["k"]` |
| `Object.keys/values/entries(obj)` | `d.keys()`, `d.values()`, `d.items()` |
| `for (const [k, v] of Object.entries(obj))` | `for k, v in d.items():` |
| `{...a, ...b}` | `a \| b` or `{**a, **b}` |
| `new Map()` with object keys | dict with tuple keys |

## Examples

[▶ examples/dicts.py](examples/dicts.py)

[▶ examples/counting.py](examples/counting.py)

## Common mistakes

- **`d[key]` for a key that might be missing** raises KeyError. Use `.get()` or check `in` first.
- **Looping `for k, v in d:`** gives "too many values to unpack". You need `.items()`.
- **Changing a dict's size while looping over it** gives `RuntimeError: dictionary changed size during iteration`. Loop over `list(d)` instead.
- **`d.get("count", 0) + 1` without storing it.** Write `d[k] = d.get(k, 0) + 1`.
- **Mutable default values shared by accident:** `dict.fromkeys(keys, [])` gives **one** list shared by every key.

## Teach it

- Start with a JSON-like object that students know from JS. The only new things are the brackets and `.get()`.
- Word counting three ways: an `if k in d` check, `d.get(k, 0) + 1`, then `Counter` (lesson 9). The same result gets shorter each time.
- Show the KeyError vs `undefined` difference. Python failing loudly is a feature: typos don't silently become `undefined`.
