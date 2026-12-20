# Shopping cart: step by step

Test as you go: `uv run pytest curriculum/m04-collections/projects/shopping-cart`

### Step 1 · `add_item`
Normalise the key first: `key = name.strip().lower()`. Then:
```python
if key in cart:
    cart[key]["qty"] += qty
else:
    cart[key] = {"price": price, "qty": qty}
```
Validate before you touch the cart, so a bad call never leaves it half-updated.

### Step 2 · `remove_item`
`cart[key]` raises KeyError for you if it's missing. When `qty is None`, or the new quantity is `<= 0`, use `del cart[key]`.

### Step 3 · `cart_total`
`sum(item["price"] * item["qty"] for item in cart.values())`, then `round(..., 2)`.

### Step 4 · `format_cart`
Build a list of lines and `"\n".join(lines)`. `name.title()` turns `"apple"` into `"Apple"`.

<details><summary>Hint: the loop</summary>

```python
for name, item in cart.items():
    line_total = item["price"] * item["qty"]
    lines.append(f"{name.title()} x{item['qty']}: ${line_total:.2f}")
```
Note the single quotes inside the f-string braces.
</details>

### Step 5 · `main`
`cart = {}`, then a `while True` loop that breaks on `"q"`. Convert the price with `float()` and the quantity with `int()`.
