---
title: Exceptions & custom errors
summary: try / except / else / finally, catching the RIGHT exception, raising your own, custom exception classes, and chaining with `raise ... from`.
runtime: browser
originals: [basics__exception.py]
requires: [oop/inheritance]
---

## The idea

```python
try:
    value = int(text)              # code that might fail
except ValueError as err:          # handle ONE specific failure
    print(f"not a number: {err}")
else:
    print("parsed", value)         # runs only if nothing was raised
finally:
    print("always runs")           # cleanup: success, failure or return
```

- **Catch specific exceptions** (`ValueError`, `KeyError`, `FileNotFoundError`). A bare `except:`, as in the original file, also swallows `KeyboardInterrupt`, typos (`NameError`) and real bugs. At the very least use `except Exception`, and log it.
- Catch several at once with `except (ValueError, TypeError):`.
- **`raise ValueError("message")`** signals a problem. A bare `raise` inside `except` re-raises the current error after logging or cleaning up.
- **Custom exceptions** are just classes: `class InsufficientFunds(Exception): ...`. Give your app one base class (`class BankError(Exception)`) and subclass it, so callers can catch everything from your code in one `except BankError`.
- **`raise NewError(...) from err`** keeps the original cause in the traceback ("The above exception was the direct cause of...").
- Python favours EAFP: try it and handle the failure, rather than checking everything first. Keep each `try` block small, so you know which line failed.

## JS → Python

| JS | Python |
|---|---|
| `try { } catch (e) { } finally { }` | `try:` / `except SomeError as e:` / `finally:` |
| `catch (e) { if (e instanceof TypeError) ... }` | `except TypeError:` (the filter is built in) |
| (no equivalent) | `else:` runs when no exception happened |
| `throw new Error("msg")` | `raise ValueError("msg")` |
| `class MyError extends Error {}` | `class MyError(Exception): pass` |
| `new Error("x", { cause: err })` | `raise MyError("x") from err` |
| `e.message` | `str(e)` / `e.args` |

## Examples

[▶ examples/handling.py](examples/handling.py)

[▶ examples/custom_errors.py](examples/custom_errors.py)

## Common mistakes

- **A bare `except:` or `except Exception: pass`** hides bugs. When something goes wrong later, you have no traceback.
- **A huge `try` block** around twenty lines. You can't tell which line raised.
- **Returning error strings** (`return "not enough fee"`) instead of raising. Callers can't tell success from failure.
- **Inheriting from `BaseException`.** Use `Exception`. `BaseException` is for system-exiting events.
- **Losing the cause:** `except KeyError: raise ConfigError("bad")` without `from err` hides what actually failed.

## Teach it

- Run the original file, then change `45/0` to `45/zero` (a NameError typo). The bare `except` prints "error happent" for a completely different bug. Narrow it to `ZeroDivisionError`.
- Build a `BankError` hierarchy (`InsufficientFunds`, `AccountLocked`) and show one `except BankError` catching both.
- Put a `return` inside `try` and a `print` in `finally`, and show that `finally` still runs.
