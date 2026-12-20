# Temperature converter: step by step

Test as you go: `uv run pytest curriculum/m01-basics/projects/temperature-converter`

### Step 1 · Two one-line formulas
Write `c_to_f` and `f_to_c`. Check with values you know: 0 °C = 32 °F, 100 °C = 212 °F, -40 is the same in both.

### Step 2 · `convert(temp, unit)`
Normalise the unit with `.strip().upper()`, call the right formula, and return `(round(value, 1), "F")` or `(round(value, 1), "C")`. Raise `ValueError` for anything else.

### Step 3 · `main()`
Read both inputs (cast the temperature with `float`). Print with `:.1f` on **both** numbers so `100` shows as `100.0`. The degree sign `°` can go straight into the string.

<details><summary>Hint</summary>

```python
value, other = convert(temp, unit_text)
print(f"{temp:.1f}°{unit_text.strip().upper()} is {value:.1f}°{other}")
```
</details>

### Step 4 · Handle a bad unit
Wrap the `convert` call in `try` / `except ValueError` like in the weight converter.
