# Concession stand: step by step

Test as you go: `uv run pytest curriculum/m04-collections/projects/concession-stand`

### Step 1 · Menu
A dict literal, plus a loop for `format_menu`: `f"{item.title():<10}${price:.2f}"`.

### Step 2 · Orders are lists
Duplicates are fine (two popcorns = `"popcorn"` twice). `add_to_order` checks `if item in menu:`, which is a dict key lookup.

### Step 3 · Totals
`sum(menu[item] for item in order)`.

### Step 4 · The receipt
`Counter(order)` counts the duplicates and keeps first-appearance order:
```python
for item, count in Counter(order).items():
    ...
```

### Step 5 · `main`
Print `format_menu(MENU)`, loop until `q`, then print `receipt(order, MENU)`. The unknown-item message should use the user's text as they typed it (stripped).
