# Stuck log

My running list of Python problems I got stuck on. The playground's **Common pitfalls** page is built
from this file, so keep the format:

```
### Short title of the problem
- **Module:** m07-oop
- **Tags:** classes, mutability
- **Source:** where I hit it (file path, project, or "classic")
- **Problem:** what I saw
- **Cause:** why it happened
- **Fix:** what to do instead

Optional code blocks / extra notes go here, until the next ### heading.
```

The first entries were collected from my original practice code during the reorganization.

---

### A class-level list is shared by every object
- **Module:** m07-oop
- **Tags:** classes, mutability, class-variables
- **Source:** curriculum/m07-oop/originals/classobj__shop.py
- **Problem:** `jisan.cart` already contained Jawad's "T Shart" and "Shorts" before Jisan added anything.
- **Cause:** `cart = []` was written in the class body, so there is **one** list attached to the class and every instance's `self.cart.append(...)` mutates that same list. In JS terms it behaves like putting the array on the prototype.
- **Fix:** Create mutable state per object inside `__init__`: `self.cart = []`. For dataclasses use `field(default_factory=list)`.

```python
class Shop:
    def __init__(self, buyer):
        self.buyer = buyer
        self.cart = []   # each shopper gets their own list
```

### A typo in a private attribute name crashes later, not where you typed it
- **Module:** m07-oop
- **Tags:** classes, encapsulation, attributeerror
- **Source:** curriculum/m07-oop/originals/oop__encapsulation.py
- **Problem:** `deposit()` raised `AttributeError: 'Bank' object has no attribute '_Bank____balance'`.
- **Cause:** I wrote `self.____balance` (four underscores) instead of `self.__balance`. Python doesn't declare attributes up front, so the typo only explodes when the line runs. Double-underscore names are also *name-mangled* to `_Bank__balance`, which makes the error message confusing.
- **Fix:** Use a single underscore (`self._balance`) for "internal" state plus `@property` for read access; let Ruff/your editor flag unknown attributes; cover every method with at least one test.

### Naming a variable `list`, `sum`, `str` or `input` breaks the built-in
- **Module:** m04-collections
- **Tags:** naming, builtins, shadowing
- **Source:** curriculum/m04-collections/originals/basics__list.py, curriculum/m02-control-flow/originals/basics__forLoop.py
- **Problem:** After `list = [10, 15, 20]`, calling `list("abc")` fails with `TypeError: 'list' object is not callable`. Same for `sum = 0` then `sum([1, 2])`.
- **Cause:** Built-ins are just names in the outermost (B) scope of LEGB. Assigning the same name in your module hides them.
- **Fix:** Use descriptive names: `numbers`, `total`, `text`. Ruff rule `A001` (flake8-builtins) can catch this.

### A file named `string.py` (or `random.py`, `json.py`) hijacks the standard library
- **Module:** m06-modules
- **Tags:** imports, modules, shadowing
- **Source:** curriculum/m03-strings/originals/mosh__string.py (was fromMosh/string.py)
- **Problem:** `import random` in another file gives `AttributeError: module 'random' has no attribute 'randint'`.
- **Cause:** Python searches the script's own folder first, so your `random.py` is imported instead of the real module.
- **Fix:** Never name your files after stdlib or installed packages. Rename, then delete the stale `__pycache__/`.

### `from module import *` makes names collide silently
- **Module:** m06-modules
- **Tags:** imports, namespaces, datetime
- **Source:** curriculum/m06-modules/originals/basics__builtInModules.py
- **Problem:** `from math import *`, `from random import *`, `from datetime import *` all dumped names into one namespace; `print(datetime.day)` printed `<attribute 'day' of 'datetime.date' objects>` instead of today's day.
- **Cause:** `*` imports overwrite each other with no warning, and `datetime.day` is an attribute on the *class*; you need an instance like `datetime.now().day`.
- **Fix:** `import math`, `import random`, `from datetime import datetime` and use qualified names: `math.ceil`, `random.randint`, `datetime.now().day`.

### Stray text in a `.py` file means nothing runs at all
- **Module:** m00-setup
- **Tags:** syntax, tracebacks
- **Source:** curriculum/m06-modules/originals/basics__autoType.py
- **Problem:** The script did nothing and showed `SyntaxError: invalid syntax` pointing at the last line `hello world`.
- **Cause:** Python parses the whole file before running line 1. One invalid line (here, typed output pasted into the file) stops everything; JS behaves the same way.
- **Fix:** Read the traceback's last line and the `^` marker first. Keep notes in `#` comments.

### `"a"` mode appends without a newline; `"w"` mode wipes the file
- **Module:** m09-files-time
- **Tags:** files, io
- **Source:** curriculum/m09-files-time/originals/basics__file.py + message.txt
- **Problem:** `message.txt` ended up as `I lover youI lover you` on one line.
- **Cause:** `write()` writes exactly the string you give it, with no automatic `\n`. `"w"` truncates first; `"a"` appends to the end.
- **Fix:** Write `"text\n"` explicitly (or use `print(..., file=f)`), and choose the mode on purpose.

### Relative file paths depend on where you run Python from
- **Module:** m09-files-time
- **Tags:** files, pathlib, cwd
- **Source:** curriculum/m09-files-time/originals/basics__file.py
- **Problem:** `open("message.txt")` worked when running from `basics/` but raised `FileNotFoundError` when VS Code ran it from the repo root.
- **Cause:** Relative paths are resolved against the **current working directory**, not the script's folder.
- **Fix:** Build paths from the script location: `Path(__file__).parent / "message.txt"`.

### A bare `except:` hides the real bug
- **Module:** m08-advanced
- **Tags:** exceptions, debugging
- **Source:** curriculum/m08-advanced/originals/basics__exception.py
- **Problem:** "error happent" was printed, but I didn't know *which* error. Typos (`NameError`) and even Ctrl+C get swallowed the same way.
- **Cause:** `except:` catches everything, including `KeyboardInterrupt` and `SystemExit`.
- **Fix:** Catch the specific error and keep the message: `except ZeroDivisionError as e: print(f"Can't divide: {e}")`.

### `is` is not `==`, and `if x is True` is usually wrong
- **Module:** m02-control-flow
- **Tags:** operators, truthiness, identity
- **Source:** curriculum/m02-control-flow/originals/basics__operators.py
- **Problem:** `if value is True:` skipped values like `1` or a non-empty list that I expected to count as true.
- **Cause:** `is` checks *identity* (same object), like JS `Object.is`; `==` checks equality. Truthiness is a third thing: `if value:`.
- **Fix:** Use `if value:` / `if not value:` for truthiness, `==` for equality, and keep `is` for `None` (`if x is None`).

### `__repr__` that prints instead of returning
- **Module:** m07-oop
- **Tags:** classes, magic-methods
- **Source:** curriculum/m07-oop/originals/classobj__school.py
- **Problem:** `print(phitron)` printed the whole school and then the odd line "All Done for now".
- **Cause:** `__repr__` must **return** a string; Python prints that return value. Printing inside it is a side effect.
- **Fix:** Build the text and return it, e.g. `return "\n".join([...])`. Use `__str__` for user-facing text, `__repr__` for debugging.

### `input()` always returns a string
- **Module:** m01-basics
- **Tags:** input, type-casting
- **Source:** classic (see curriculum/m01-basics/originals/mosh__typeConversion.py for the right way)
- **Problem:** `age = input("Age: "); print(age + 1)` raises `TypeError: can only concatenate str (not "int") to str`.
- **Cause:** Unlike JS, Python never coerces `"20" + 1` automatically.
- **Fix:** Convert explicitly: `age = int(input("Age: "))`, and handle `ValueError` for bad input.

### `case NAME:` in a match captures everything
- **Module:** m02-control-flow
- **Tags:** match-case, patterns
- **Source:** classic
- **Problem:** With `OK = 200`, a `match status:` that has `case OK:` first treated 404 as OK, and Python refused to compile the cases after it ("makes remaining patterns unreachable").
- **Cause:** A bare name in a pattern is a **capture pattern**. It doesn't compare against your variable; it matches anything and rebinds the name.
- **Fix:** Use literals (`case 200:`) or dotted names (`case Status.OK:` with an `Enum`, `case http.HTTPStatus.OK:`), which are compared by value.

### `if day == "sat" or "sun":` is always true
- **Module:** m02-control-flow
- **Tags:** truthiness, operators
- **Source:** classic
- **Problem:** Every day of the week was treated as the weekend.
- **Cause:** It parses as `(day == "sat") or "sun"`, and the non-empty string `"sun"` is truthy.
- **Fix:** `if day in ("sat", "sun"):`

### `x = value or default` throws away a real 0
- **Module:** m02-control-flow
- **Tags:** truthiness, defaults
- **Source:** classic
- **Problem:** `count = user_count or 10` turned a legitimate `0` into 10.
- **Cause:** `or` returns the right side whenever the left side is falsy, and `0`, `""` and `[]` are all falsy. Python has no `??` operator.
- **Fix:** `count = 10 if user_count is None else user_count`.

### `continue` before the counter update makes a `while` loop hang
- **Module:** m02-control-flow
- **Tags:** loops, while
- **Source:** curriculum/m02-control-flow/originals/basics__whileLoop.py
- **Problem:** A `while` loop that skips one value with `continue` never finishes.
- **Cause:** If `i += 1` comes after the `continue`, the skipped iteration never moves the counter forward, so the same value is skipped forever.
- **Fix:** Update the counter first, as the original file does, or use `for i in range(...)`, which can't forget to advance.

### A default argument like `sleep=time.sleep` is fixed when the function is defined
- **Module:** m02-control-flow
- **Tags:** testing, functions, defaults
- **Source:** curriculum/m02-control-flow/projects/countdown-timer
- **Problem:** Monkeypatching `time.sleep` in a test didn't stop `countdown()` from really sleeping.
- **Cause:** Default values are evaluated **once**, when `def` runs, so the parameter still points at the original function.
- **Fix:** Pass the fake explicitly (`countdown(3, sleep=fake)`), patch the caller's lookup, or use `sleep=None` and resolve it inside the function.

### `re.match` accepts `"12abc"` as a number
- **Module:** m03-strings
- **Tags:** regex, validation
- **Source:** classic
- **Problem:** A "digits only" check with `re.match(r"\d+", text)` let `"12abc"` through.
- **Cause:** `re.match` anchors only at the **start** of the string. Anything can follow the match.
- **Fix:** Validate with `re.fullmatch(r"\d+", text)`, or anchor both ends with `^...$` (and beware that `$` also matches before a trailing newline).

### `"\b"` in a regex is a backspace, not a word boundary
- **Module:** m03-strings
- **Tags:** regex, strings, escapes
- **Source:** classic
- **Problem:** `re.findall("\bcat\b", "a cat")` found nothing.
- **Cause:** In a normal string literal, `\b` is the backspace character (`\x08`), so the regex engine never sees a word boundary.
- **Fix:** Always write patterns as raw strings: `r"\bcat\b"`.

### `s.upper()` on its own line does nothing
- **Module:** m03-strings
- **Tags:** strings, immutability
- **Source:** curriculum/m03-strings/originals/mosh__string.py
- **Problem:** After calling `course.upper()` and `course.replace(...)`, `course` still printed the original text.
- **Cause:** Strings are immutable. Every method returns a **new** string, and the result was discarded.
- **Fix:** Assign the result: `course = course.upper()`.

### `[[0] * 3] * 3` puts the same row in the grid three times
- **Module:** m04-collections
- **Tags:** lists, 2d, aliasing
- **Source:** classic
- **Problem:** Setting `board[0][0] = "X"` put an X in the first column of every row.
- **Cause:** `* 3` copies the **reference** to the inner list, not the list itself, so all three rows are one object.
- **Fix:** Build each row separately: `[[0] * 3 for _ in range(3)]`.

### `b = a` doesn't copy a list
- **Module:** m04-collections
- **Tags:** lists, aliasing, mutability
- **Source:** classic
- **Problem:** Appending to `b` also changed `a`, and a function that appended to its argument changed the caller's list.
- **Cause:** Assignment and argument passing bind another **name** to the same object. Nothing is copied (same as JS arrays).
- **Fix:** Copy explicitly when you need independence: `b = a.copy()`, `a[:]` or `list(a)`. Use `copy.deepcopy` for nested data.

### Just reading a missing key on a `defaultdict` creates it
- **Module:** m04-collections
- **Tags:** dicts, defaultdict
- **Source:** classic
- **Problem:** After `if groups["x"]:` the dict suddenly contained `"x": []`.
- **Cause:** A `defaultdict` calls its factory on **any** lookup of a missing key, including reads.
- **Fix:** Check membership with `"x" in groups`, or read with `groups.get("x")`, which doesn't insert.

### A function that prints instead of returning
- **Module:** m05-functions
- **Tags:** functions, return, None
- **Source:** basics__function.py (`doubleIt`)
- **Problem:** `doubleIt(5) + 1` crashed with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
- **Cause:** The function used `print(...)` and had no `return`, so it returned `None`. Printing shows text, but gives the caller nothing.
- **Fix:** `return num * 2`, and leave printing to `main()`.

### Mutable default argument shared between calls
- **Module:** m05-functions
- **Tags:** functions, defaults, mutability
- **Source:** classic
- **Problem:** `add_item("b")` returned `['a', 'b']` even though only `"b"` was passed.
- **Cause:** A default value is evaluated **once**, when `def` runs. A `[]` default is the same list on every call.
- **Fix:** `def add_item(item, items=None):` then `if items is None: items = []`.

### `UnboundLocalError` when updating a global inside a function
- **Module:** m05-functions
- **Tags:** scope, global
- **Source:** basics__scope.py (`buyThings`)
- **Problem:** `balance = balance - price` inside a function raised `UnboundLocalError: cannot access local variable 'balance'`.
- **Cause:** Assigning to a name anywhere in a function makes it local for the **whole** function, so the read on the right side finds an unset local.
- **Fix:** Pass the value in and return the new one (`balance = buy(balance, price)`). `global balance` works too, but it hides state and makes testing harder.

### Lambdas created in a loop all use the last value
- **Module:** m05-functions
- **Tags:** closures, lambda, late binding
- **Source:** classic
- **Problem:** `[lambda x: x * i for i in range(3)]` produced three functions that all multiplied by 2.
- **Cause:** Closures capture the **variable**, not its value at creation time. By the time they run, `i` is 2.
- **Fix:** Bind the current value as a default: `lambda x, i=i: x * i`.

### `cards = random.shuffle(cards)` sets cards to None
- **Module:** m05-functions
- **Tags:** random, in-place, None
- **Source:** classic
- **Problem:** After shuffling, `cards` was `None`.
- **Cause:** `random.shuffle` (like `list.sort`) works **in place** and returns `None`.
- **Fix:** Call it on its own line, `random.shuffle(cards)`, or use `random.sample(cards, len(cards))` for a new list.

### `from datetime import *` then `datetime.day` prints nonsense
- **Module:** m06-modules
- **Tags:** imports, star import, datetime
- **Source:** basics__builtInModules.py
- **Problem:** `print(datetime.day)` printed `<attribute 'day' of 'datetime.date' objects>` instead of today's day.
- **Cause:** The star import brought in the **class** `datetime`, so `.day` is the attribute descriptor on the class, not a value. Star imports also hide where names come from.
- **Fix:** `from datetime import datetime`, then `datetime.now().day`. Prefer explicit imports over `*`.

### A file named after a module shadows it
- **Module:** m06-modules
- **Tags:** imports, sys.path, naming
- **Source:** classic
- **Problem:** `import random` followed by `random.randint(1, 6)` failed with `AttributeError: module 'random' has no attribute 'randint'`.
- **Cause:** The project had its own `random.py`. The script's folder comes first on `sys.path`, so Python imported that file instead of the standard library.
- **Fix:** Rename the file (e.g. `dice.py`) and delete any stale `__pycache__`.

### Importing a module runs its top-level code
- **Module:** m06-modules
- **Tags:** imports, __main__, testing
- **Source:** classic
- **Problem:** Running the tests hung and waited for keyboard input.
- **Cause:** The module called `input()` and `print()` at the top level, and importing a module runs it from top to bottom.
- **Fix:** Put the program in `main()` and call it only under `if __name__ == "__main__":`.

### `attempted relative import with no known parent package`
- **Module:** m06-modules
- **Tags:** packages, relative imports
- **Source:** classic
- **Problem:** `python store/cart.py` failed on `from .pricing import ...`.
- **Cause:** Run as a plain script, `cart.py` isn't part of a package, so a leading dot means nothing.
- **Fix:** Run from the project root as a module, `python -m store.cart`, or run the real entry point (`main.py`) that imports the package.

### A class-level list shared by every object
- **Module:** m07-oop
- **Tags:** classes, class attributes, mutability
- **Source:** classobj__shop.py
- **Problem:** Items added to Jawad's cart also appeared in Jisan's cart.
- **Cause:** `cart = []` in the class body is a **class** attribute, so there's one list for every instance. `self.cart.append(...)` mutates that shared list.
- **Fix:** Create per-object data in `__init__`: `self.cart = []`.

### Forgetting `super().__init__()` in a subclass
- **Module:** m07-oop
- **Tags:** inheritance, super
- **Source:** classic
- **Problem:** `phone.brand` raised `AttributeError: 'Phone' object has no attribute 'brand'`.
- **Cause:** The child defined its own `__init__`, so Python never ran the parent's, and the parent's attributes were never set.
- **Fix:** Call `super().__init__(brand, price, ...)` in the child's `__init__`.

### `__repr__` that prints instead of returning
- **Module:** m07-oop
- **Tags:** dunder methods, repr
- **Source:** classobj__school.py
- **Problem:** `print(school)` printed the whole school, then the words "All Done for now".
- **Cause:** `__repr__`/`__str__` must **return** a string. The method printed as a side effect and returned a placeholder.
- **Fix:** Build the lines in a list and `return "\n".join(lines)`.

### Typos in dunder names fail silently
- **Module:** m07-oop
- **Tags:** classes, __init__
- **Source:** classic
- **Problem:** `Laptop("Dell", 16)` raised `TypeError: Laptop() takes no arguments`.
- **Cause:** The constructor was spelled `__int__`, so Python treated it as an ordinary method and used the default `__init__`.
- **Fix:** Spell it `__init__`. Watch for one-underscore and missing-letter variants (`_init_`, `__intit__`).

### A bare `except:` hides unrelated bugs
- **Module:** m08-advanced
- **Tags:** exceptions, debugging
- **Source:** basics__exception.py
- **Problem:** The program printed "error happent" for a typo (`NameError`), not just for division by zero, and the real bug went unnoticed.
- **Cause:** A bare `except:` catches **every** exception, including NameError, TypeError and even Ctrl+C.
- **Fix:** Catch what you expect, `except ZeroDivisionError:`, and let everything else crash with a traceback.

### A decorator without `functools.wraps` renames the function
- **Module:** m08-advanced
- **Tags:** decorators, functools
- **Source:** classic
- **Problem:** Logs and FastAPI route names showed `wrapper` instead of the real function name, and the docstring disappeared.
- **Cause:** The decorator returned its inner `wrapper` function, which has its own `__name__` and `__doc__`.
- **Fix:** Decorate the inner function with `@functools.wraps(func)`.

### A generator can only be used once
- **Module:** m08-advanced
- **Tags:** generators, iterators
- **Source:** classic
- **Problem:** The second loop over the results printed nothing, and there was no error.
- **Cause:** Generators (and `zip`, `map`, `filter`, file objects) are iterators. Once they reach the end, they stay exhausted.
- **Fix:** Call the generator function again for a fresh iterator, or store `list(gen)` if you need the values twice.

### Type hints don't validate anything at runtime
- **Module:** m08-advanced
- **Tags:** type hints, validation
- **Source:** classic
- **Problem:** `def f(age: int)` happily accepted `"thirty"`, and the bug surfaced far away.
- **Cause:** Python ignores annotations when running code. Only tools (mypy, pyright, editors) and libraries that read them (Pydantic, FastAPI) act on them.
- **Fix:** Run a type checker in CI, and validate external input with Pydantic (M12) or explicit checks.

### Blank lines between every CSV row on Windows
- **Module:** m09-files-time
- **Tags:** csv, files, windows
- **Source:** classic
- **Problem:** The CSV opened in Excel with an empty row after each real row.
- **Cause:** The csv module writes its own `\r\n` line endings, and a text-mode file on Windows turns `\n` into `\r\n` again, giving `\r\r\n`.
- **Fix:** Always open CSV files with `newline=""`, both when reading and when writing.

### `json.load(text)` fails with `'str' object has no attribute 'read'`
- **Module:** m09-files-time
- **Tags:** json, files
- **Source:** classic
- **Problem:** Parsing an API response with `json.load(response_text)` crashed.
- **Cause:** `load`/`dump` work on open file objects; `loads`/`dumps` (with an **s**, for string) work on strings.
- **Fix:** `json.loads(text)` for strings, `json.load(f)` inside `with open(...) as f:`.

### `timedelta.seconds` is not the total number of seconds
- **Module:** m09-files-time
- **Tags:** datetime, timedelta
- **Source:** classic
- **Problem:** A countdown jumped from `86405` seconds to `5` once it was longer than a day.
- **Cause:** A `timedelta` stores days, seconds and microseconds separately. `.seconds` is only the part under one day.
- **Fix:** Use `int(delta.total_seconds())`, then `divmod` it into hours, minutes and seconds.

### `ZoneInfoNotFoundError` on Windows
- **Module:** m09-files-time
- **Tags:** datetime, timezones, windows
- **Source:** curriculum/m09-files-time/05-dates-times/examples/clock.py
- **Problem:** `ZoneInfo("Asia/Dhaka")` raised `ZoneInfoNotFoundError: 'No time zone found with key Asia/Dhaka'`, but the same code worked on a Mac.
- **Cause:** `zoneinfo` reads the operating system's time zone database. Linux and macOS ship one; Windows doesn't.
- **Fix:** `uv add tzdata` (a pure-Python copy of the database). For fixed offsets you can also use `timezone(timedelta(hours=6))`.

### `can't compare offset-naive and offset-aware datetimes`
- **Module:** m09-files-time
- **Tags:** datetime, timezones
- **Source:** classic
- **Problem:** Comparing `datetime.now()` with a timestamp parsed from an API raised `TypeError`.
- **Cause:** `datetime.now()` has no time zone (naive), while `fromisoformat("...+00:00")` gives an aware datetime. Python refuses to guess how they relate.
- **Fix:** Use aware datetimes everywhere: `datetime.now(UTC)`, and convert to local time only for display.

### `RuntimeError: can't start new thread` in the browser playground
- **Module:** m10-concurrency-web
- **Tags:** threading, pyodide, browser
- **Source:** curriculum/m10-concurrency-web/01-threading
- **Problem:** Threading code that works with `uv run` crashed in the playground.
- **Cause:** Pyodide runs Python in WebAssembly inside a browser worker, which can't start OS threads.
- **Fix:** Run threading code locally. In the browser, `asyncio` works for concurrent waiting.

### `coroutine '...' was never awaited`
- **Module:** m10-concurrency-web
- **Tags:** async, asyncio
- **Source:** classic
- **Problem:** `result = fetch("a")` inside an async function gave a coroutine object instead of data, plus a `RuntimeWarning`.
- **Cause:** Calling an `async def` function only creates a coroutine. Unlike a JS promise, it doesn't start running until it's awaited or scheduled.
- **Fix:** `await fetch("a")`, or `asyncio.gather(...)` / `asyncio.create_task(...)` to run several at once.

### A blocking call inside `async def` freezes everything
- **Module:** m10-concurrency-web
- **Tags:** async, requests, performance
- **Source:** classic
- **Problem:** Ten "concurrent" requests in `asyncio.gather` took ten times as long as one.
- **Cause:** `requests.get` and `time.sleep` block the thread, and with it the event loop, so nothing else can run.
- **Fix:** Use async libraries (`httpx.AsyncClient`, `asyncio.sleep`), or `await asyncio.to_thread(blocking_fn, ...)`.

### `requests` without `timeout=` can hang forever
- **Module:** m10-concurrency-web
- **Tags:** http, requests
- **Source:** classic
- **Problem:** A script sat silently for minutes on one request.
- **Cause:** `requests` has no default timeout.
- **Fix:** Pass `timeout=10` (or `(connect, read)`) on every call, and catch `requests.RequestException`.

### `requests` doesn't raise on 404 or 500
- **Module:** m10-concurrency-web
- **Tags:** http, requests, errors
- **Source:** classic
- **Problem:** `r.json()["results"]` failed with a confusing `KeyError` because the response was an error page.
- **Cause:** A response with any status code counts as success for `requests`, just as it does for JS `fetch`.
- **Fix:** Call `r.raise_for_status()` before using the body.

### `bool(os.getenv("DEBUG"))` is True for `"false"`
- **Module:** m10-concurrency-web
- **Tags:** env-vars, config, truthiness
- **Source:** classic
- **Problem:** Debug mode stayed on in production with `DEBUG=false`.
- **Cause:** Environment values are strings, and every non-empty string is truthy.
- **Fix:** `os.getenv("DEBUG", "").lower() in {"1", "true", "yes", "on"}`, or let pydantic-settings parse it.

### Patching a built-in in a test breaks pytest itself
- **Module:** m11-testing
- **Tags:** testing, monkeypatch, builtins
- **Source:** curriculum/m11-testing/05-ruff/tests/test_ex02_except_and_none.py (first draft)
- **Problem:** To check that `to_int()` doesn't swallow Ctrl+C, a test replaced `int` in `__builtins__` with a function that raises `KeyboardInterrupt`. The whole pytest run then crashed with `ValueError: was already stopped` from pytest's own capture code.
- **Cause:** Built-ins are shared by everything in the process, pytest included. `monkeypatch` restores them after the test, but pytest called `int()` itself before that happened.
- **Fix:** Don't patch built-ins. Pass in an object that triggers the behaviour instead. Here that's a class whose `__int__` raises `KeyboardInterrupt`, so only the code under test is affected.

### `ruff format` removed the brackets from `except (ValueError, TypeError):`
- **Module:** m11-testing
- **Tags:** ruff, formatting, python-3.14
- **Source:** curriculum/m11-testing/05-ruff/solutions/ex02_except_and_none.py
- **Problem:** After formatting, the code read `except ValueError, TypeError:`, which looks like the old Python 2 syntax.
- **Cause:** Python 3.14 (PEP 758) allows several exception types without brackets, and Ruff's formatter uses that style when `target-version = "py314"`. In Python 2 the same line meant "catch ValueError and name it TypeError".
- **Fix:** Nothing is wrong on 3.14. If the code must also run on older Pythons, set an older `target-version` (e.g. `"py312"`) so the brackets stay.
