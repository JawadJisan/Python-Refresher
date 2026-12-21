---
title: JSON
summary: "`json.loads`/`dumps` and `load`/`dump`, how Python types map to JSON, pretty-printing, and saving app state to a file. The bread and butter of APIs and LLM tool calls."
runtime: browser
requires: [files-time/text-files, collections/dictionaries]
---

## The idea

You already know JSON from JS. In Python the `json` module turns text into dicts/lists and back:

```python
import json

data = json.loads('{"name": "Ada", "tags": ["math"], "admin": false, "boss": null}')
data["name"]          # 'Ada'  -> a plain dict, not an object with dot access
data["admin"]         # False  (JSON false -> Python False)
data["boss"]          # None   (JSON null  -> Python None)

text = json.dumps(data, indent=2)            # dict -> str, pretty
```

The `s` stands for *string*: `loads`/`dumps` work on strings, `load`/`dump` work on open files:

```python
from pathlib import Path

with open("settings.json", "w", encoding="utf-8") as f:
    json.dump({"theme": "dark"}, f, indent=2)

settings = json.loads(Path("settings.json").read_text(encoding="utf-8"))
```

| JSON | Python |
|---|---|
| object `{}` | `dict` |
| array `[]` | `list` (tuples are written as arrays too) |
| string | `str` |
| number | `int` or `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

- **Keys are always strings in JSON.** `json.dumps({1: "a"})` gives `'{"1": "a"}'`, and loading it back gives the key `"1"`, not `1`.
- **Not everything serializes.** `datetime`, `set`, `Decimal` and your own classes raise `TypeError: Object of type X is not JSON serializable`. Convert them first (`dt.isoformat()`, `list(s)`, `dataclasses.asdict(obj)`), or pass `default=str` as a quick fallback.
- Bad input raises `json.JSONDecodeError` (a subclass of `ValueError`) with the line and column.
- `ensure_ascii=False` keeps `"ঢাকা"` readable instead of writing `"ঢ..."`. `sort_keys=True` gives stable output for diffs and tests.

This is the same JSON you'll send to and get back from LLM APIs: tool-call arguments arrive as a JSON string you `json.loads`, and structured output is a dict you validate (M12 does that with Pydantic).

## JS → Python

| JS | Python |
|---|---|
| `JSON.parse(text)` | `json.loads(text)` |
| `JSON.stringify(obj, null, 2)` | `json.dumps(obj, indent=2)` |
| `await fs.readFile` + `JSON.parse` | `json.load(f)` or `json.loads(path.read_text())` |
| `obj.name` | `obj["name"]` (or `obj.get("name")` when it may be missing) |
| `toJSON()` method | `default=` function, or convert before dumping |
| `try { JSON.parse } catch (e) {}` | `except json.JSONDecodeError as e:` |

## Examples

[▶ examples/settings.py](examples/settings.py)

## Common mistakes

- **Mixing up `load` and `loads`.** `json.load(text)` fails with `AttributeError: 'str' object has no attribute 'read'`. `s` means string.
- **Dot access on parsed JSON.** `data.name` is an `AttributeError`; use `data["name"]`.
- **Expecting int keys back.** After a round trip `{1: "a"}` becomes `{"1": "a"}`.
- **Dumping a `datetime` or `set`** and getting `TypeError: ... is not JSON serializable`.
- **Writing JSON by hand with f-strings.** Quotes and backslashes in values break it. Always build a dict and `dumps` it.
- **Python repr is not JSON.** `str({"a": True})` is `{'a': True}`, with single quotes and a capital T. `json.loads` rejects it.

## Teach it

- Paste a real API response (GitHub's `https://api.github.com/users/<name>` works) into `json.loads` and explore it in the REPL with `.keys()`.
- Round-trip `{1: "a", "when": datetime.now()}` and let the class find both problems.
- Show `print(data)` next to `print(json.dumps(data))` so students see why Python repr is not JSON.
