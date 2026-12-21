---
title: Fixtures, parametrize & monkeypatch
summary: "Sharing setup with fixtures, one test for many cases with `@pytest.mark.parametrize`, and swapping out clocks, env vars and network clients with injection and `monkeypatch`."
runtime: browser
requires: [testing/pytest-basics, advanced/decorators, advanced/context-managers]
map_example: examples/fixtures_demo.py
---

## The idea

**Parametrize: one test, many cases.** Instead of copy-pasting a test per input, list the cases and let pytest run each one separately (each case passes or fails on its own line):

```python
@pytest.mark.parametrize(("text", "expected"), [
    ("Hello World", "hello-world"),
    ("  Python 3.14!  ", "python-3-14"),
])
def test_slugify(text, expected):
    assert slugify(text) == expected
```

**Fixtures: shared setup, by name.** A function decorated with `@pytest.fixture` builds something a test needs. A test asks for it by naming it as a parameter, and pytest calls the fixture and passes the result in. Code after a `yield` in the fixture is teardown, which runs even if the test fails (it's a context manager, M8).

```python
@pytest.fixture
def cart():
    return Cart(tax_rate=0.2)

def test_empty_cart_total(cart):          # pytest passes cart() in
    assert cart.total() == 0
```

pytest ships fixtures you'll use constantly:

| Fixture | Gives you |
|---|---|
| `tmp_path` | a fresh empty folder (`pathlib.Path`) per test, so file code never touches real files |
| `capsys` | `capsys.readouterr().out` is everything the test printed |
| `monkeypatch` | temporarily replace attributes, env vars, dict items; all undone after the test |
| `caplog` | captured log records (next lessons) |

**Fakes for slow or unpredictable things.** Clocks, randomness, the network and LLM APIs make tests slow or flaky. Two ways to swap them out:

1. **Injection (preferred).** Make the dependency a parameter with a sensible default: `def greeting(clock=datetime.now)`. Production code calls `greeting()`; tests call `greeting(clock=lambda: datetime(2026, 1, 1, 9))`. You've done this already with `rng` (M5), the alarm clock's `sleep` (M9) and the weather `session` (M10).
2. **`monkeypatch`, when you can't change the signature.** `monkeypatch.setattr(module, "WeatherClient", FakeWeatherClient)` replaces the name the code looks up, and `monkeypatch.setenv("API_KEY", "test")` sets an env var. Both are undone when the test ends.

A **fake** is a small class with the same methods as the real thing, returning canned data and recording calls (`self.calls.append(city)`), so tests can check *what was asked* as well as what came back.

## JS → Python

| Jest / Vitest | pytest |
|---|---|
| `test.each([...])("...", (a, b) => ...)` | `@pytest.mark.parametrize(("a", "b"), [...])` |
| `beforeEach` / `afterEach` | a fixture (setup, `yield`, teardown) |
| `jest.fn()` / `vi.fn()` | a small fake class, or `unittest.mock.Mock()` |
| `jest.spyOn(obj, "method")` | `monkeypatch.setattr(obj, "method", fake)` |
| `process.env.X = "1"` in a test | `monkeypatch.setenv("X", "1")` (auto-restored) |
| `vi.useFakeTimers()` | inject a `clock` / `sleep` function |
| `os.tmpdir()` + cleanup | `tmp_path` |

## Examples

[▶ examples/fixtures_demo.py](examples/fixtures_demo.py)

## Common mistakes

- **Calling a fixture yourself** (`cart()` inside a test). Ask for it as a parameter instead; pytest wires it up.
- **Patching the wrong name.** `monkeypatch.setattr` must replace the name *where it's looked up*. If `report.py` did `from weather import WeatherClient`, patch `report.WeatherClient`, not `weather.WeatherClient`.
- **Fakes that drift from the real API.** Keep the same method names and argument order, or tests pass while production breaks.
- **Writing to real files or reading the real clock in tests.** Use `tmp_path` and injected clocks; tests must give the same answer every run.
- **Parametrize names as one string with spaces** (`"text expected"`). Use `"text,expected"` or a tuple of names.
- **Mocking everything.** If a test only checks that mocks were called in order, it tests the mocks. Fake the edges (network, clock, disk), and run your own logic for real.

## Teach it

- Take a test file with three copy-pasted tests and refactor it to one parametrized test live. Count the lines saved.
- Write `greeting()` that calls `datetime.now()` and ask "how do you test the evening branch at 10 a.m.?" Then add `clock=` and the problem disappears.
- Show the order of a `yield` fixture with prints: setup, test, teardown. Then make the test fail and show that teardown still runs.
