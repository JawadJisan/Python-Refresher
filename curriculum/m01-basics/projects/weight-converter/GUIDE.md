# Weight converter: step by step

Test as you go: `uv run pytest curriculum/m01-basics/projects/weight-converter`

### Step 1 · Normalise the unit
Inside `convert_weight`, clean the unit: `unit = unit.strip().lower()`. Now `" KG "` and `"kg"` look the same.

### Step 2 · Branch on the unit
- `"kg"` or `"k"` → pounds: `value / KG_PER_LB`
- `"lb"` or `"l"` → kilograms: `value * KG_PER_LB`
- otherwise → `raise ValueError(f"Unknown unit: {unit}")`

<details><summary>Hint: checking several options</summary>

`if unit in ("kg", "k"):` reads better than `if unit == "kg" or unit == "k":`.
</details>

### Step 3 · Return a pair
`return round(converted, 2), "lb"`. Returning two values with a comma creates a tuple.

### Step 4 · `main()`
Cast the weight with `float(...)`. Call `convert_weight` and print with `:.2f`, because `round(68.0, 2)` displays as `68.0`, not `68.00`.

### Step 5 · Don't crash on bad units
You'll learn `try`/`except` properly in M8, but here's the shape you need:

```python
try:
    value, unit = convert_weight(weight, unit_text)
except ValueError:
    print(f"Unknown unit: {unit_text}")
    return
```
