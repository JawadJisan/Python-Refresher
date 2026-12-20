# Compound interest: step by step

Test as you go: `uv run pytest curriculum/m02-control-flow/projects/compound-interest`

### Step 1 · The formula
`future_value` is one line plus `round(..., 2)`. Check it in the REPL: `1000 * 1.05 ** 10` ≈ `1628.89`.

### Step 2 · The table
Loop `for year in range(1, years + 1):` and append `(year, future_value(principal, rate, year))`. Reusing your function means the numbers always agree.

### Step 3 · Validating input
```python
while True:
    text = input(prompt)
    try:
        value = float(text)
    except ValueError:
        print("Please enter a number.")
        continue
    if value > 0:
        return value
    print("Must be greater than zero.")
```
`float("five")` raises `ValueError`, and `try`/`except` catches it (M8 goes deeper).

<details><summary>Hint: no try/except version</summary>

`text.replace(".", "", 1).isdigit()` is True for `"5"` and `"2.5"`, but False for `"-5"`. That's fine here, since negative numbers are invalid anyway.
</details>

### Step 4 · Thousands separators
`f"{1102.5:,.2f}"` → `1,102.50`. The `,` adds the separators.
