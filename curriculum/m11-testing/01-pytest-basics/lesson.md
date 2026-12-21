---
title: pytest basics
summary: "Writing your own tests: plain `assert`, test discovery, `pytest.raises` for errors, `pytest.approx` for floats, and choosing cases that actually catch bugs."
runtime: browser
requires: [functions/def-and-return, advanced/exceptions, modules/imports]
map_example: examples/first_tests.py
---

## The idea

You've been *running* tests since M1. Now you write them. A pytest test is just a function whose name starts with `test_`, in a file whose name starts with `test_`, that uses plain `assert`:

```python
# test_prices.py
from prices import add_tax

def test_adds_twenty_percent():
    assert add_tax(100) == 120

def test_zero_stays_zero():
    assert add_tax(0) == 0
```

Run `uv run pytest` and pytest **finds** every `test_*.py`, calls every `test_*` function, and reports which ones raised. There are no `expect(...).toBe(...)` matchers. When an `assert` fails, pytest rewrites it to show both sides:

```text
>       assert add_tax(100) == 120
E       assert 119.99999 == 120
```

- **Errors are results too.** `with pytest.raises(ValueError, match="negative"):` passes only if the block raises that exception *and* its message matches the regex.
- **Floats need `pytest.approx`.** `0.1 + 0.2 == 0.3` is False in every language. `assert total == pytest.approx(0.3)` compares within a tiny tolerance.
- **One behaviour per test.** Name it after what it proves (`test_rejects_negative_age`), so the failure list reads like a bug report.
- **Arrange, act, assert.** Set up inputs, call the thing once, then check. If a test needs a paragraph of setup, the code under test probably needs a simpler interface.
- **Good cases catch bugs.** A test that only checks the happy path passes for broken code too. Think about edges: empty input, one item, duplicates, negative numbers, extra spaces, upper case. The exercises here make that concrete: your checks must pass the correct code **and** fail some deliberately broken versions ("mutants").
- Useful flags: `-x` (stop at the first failure), `-k slug` (only tests whose name matches), `-v` (one line per test), `--lf` (rerun last failures).

## JS → Python

| Jest / Vitest | pytest |
|---|---|
| `test("adds tax", () => {...})` | `def test_adds_tax():` |
| `expect(x).toBe(3)` / `toEqual` | `assert x == 3` |
| `expect(fn).toThrow(/negative/)` | `with pytest.raises(ValueError, match="negative"):` |
| `expect(x).toBeCloseTo(0.3)` | `assert x == pytest.approx(0.3)` |
| `*.test.ts` files | `test_*.py` files (or `*_test.py`) |
| `npx vitest -t slug` | `pytest -k slug` |
| `describe(...)` blocks | a test file, or a `class TestSlug:` with `test_` methods |

## Examples

[▶ examples/first_tests.py](examples/first_tests.py)

[▶ examples/failing_test.py](examples/failing_test.py)

Both call `pytest.main([__file__])` at the bottom, so you can run the file directly. Normally you'd put tests in `test_*.py` and run `uv run pytest`.

## Common mistakes

- **A function name without the `test_` prefix.** pytest silently skips it, and "0 tests ran" looks like success at a glance.
- **`assert (x == 1, "message")`.** That asserts a non-empty tuple, which is always true. Write `assert x == 1, "message"`.
- **Comparing floats with `==`.** Use `pytest.approx`.
- **`pytest.raises` around too much code.** Only the line that should raise belongs inside the `with`, or a different line raising the same error passes the test for the wrong reason.
- **Only testing the happy path.** If deleting a line of the real code doesn't fail any test, you're missing a case.
- **Tests that depend on each other's order or leftover state.** Each test should set up what it needs.

## Teach it

- Write `add_tax` with a bug, write one happy-path test, and watch it pass. Then add an edge case and watch it catch the bug. That's the whole argument for tests.
- Show the rewritten assertion output side by side with a Jest diff. Students like that there's nothing to import for basic checks.
- Play "mutant": students write checks, you swap in a broken implementation, and they see whether their checks notice.
