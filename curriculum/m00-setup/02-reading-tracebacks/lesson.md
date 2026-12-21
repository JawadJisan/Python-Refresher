---
title: Reading tracebacks
summary: Read errors bottom-up, recognize the 8 exceptions you'll see 90% of the time, and fix them fast.
runtime: browser
originals: [basics__autoType.py]
requires: [setup/running-python]
---

## The idea

When Python crashes it prints a **traceback**, which is the call stack at the moment of the error. Read it **from the bottom up**:

```text
Traceback (most recent call last):
  File "shop.py", line 9, in <module>
    checkout(cart)
  File "shop.py", line 5, in checkout
    total = total + item["price"]
                    ~~~~^^^^^^^^^
KeyError: 'price'
```

1. **Last line**: the exception *type* (`KeyError`) and *message* (`'price'`). That's what went wrong.
2. **The frame just above it**: the file, line number and the exact code that failed. In recent Python versions, `~~~^^^` points at the culprit.
3. **Frames further up**: how execution got there. The first frames you wrote yourself are usually where the bug is.

The usual suspects:

| Exception | Typical cause |
|---|---|
| `SyntaxError` / `IndentationError` | Python couldn't parse the file, so **nothing** ran |
| `NameError` | a typo, or using a variable before assigning it |
| `TypeError` | wrong type for the operation: `"Age: " + 30`, calling a non-function |
| `ValueError` | right type, bad value: `int("abc")` |
| `IndexError` | list index past the end |
| `KeyError` | dict key doesn't exist |
| `AttributeError` | object has no such attribute/method: `None.upper()`, typos in `self.x` |
| `ZeroDivisionError` | dividing by zero |

## JS → Python

| JS | Python |
|---|---|
| `ReferenceError: x is not defined` | `NameError: name 'x' is not defined` |
| `TypeError: x.foo is not a function` | `AttributeError` / `TypeError: 'int' object is not callable` |
| `undefined` from `obj.missing` (silent) | `AttributeError`, or `KeyError` for dicts (loud) |
| `arr[99]` → `undefined` (silent) | `IndexError: list index out of range` (loud) |
| `"Age: " + 30` → `"Age: 30"` | `TypeError: can only concatenate str (not "int") to str` |
| Stack trace: newest call **first** | Traceback: newest call **last** |

Python is louder than JS. Many bugs that would silently produce `undefined` in JS raise an error right away in Python, and that's a feature.

## Examples

Each block triggers a different error, catches it, and prints what you'd see in a traceback's last line:

[▶ examples/common_errors.py](examples/common_errors.py)

A real crash through two function calls. Run it and read the traceback bottom-up:

[▶ examples/crash.py](examples/crash.py)

## Common mistakes

- **Reading the traceback top-down.** The first lines are the *oldest* calls. Jump to the last line.
- **Fixing the line that's reported for a `SyntaxError` when the problem is the line before.** A missing `)` or `"` often gets reported one line late.
- **Treating `AttributeError: 'NoneType' object has no attribute …` as a typo.** It usually means a function returned `None` (forgot `return`, or a method like `list.sort()` that works in place).
- **Swallowing errors with a bare `except:`.** You lose the traceback that would have told you the answer (see M8).

## Teach it

- Show the same `KeyError` traceback and ask: "Which line do we read first?" Repeat until it's reflex.
- **Bug bingo:** hand out the exercise files. Each one raises a different exception. Students name the exception *before* running, then fix it.
- Pair it with JS: show `[1,2,3][10]` in the browser console (undefined) vs Python (IndexError). It's a good discussion of "fail loud vs fail quiet".
