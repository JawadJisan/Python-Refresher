---
title: Shopping cart
summary: A cart as a dict of dicts. Add, remove, total and print it, with input validation and no global state.
runtime: browser
skills: [dicts, nested data, loops, f-strings, raising errors]
---

## Goal

Build the logic behind a shopping cart, then a small text interface to fill it.

## Requirements

The cart is a dict: `{"apple": {"price": 0.5, "qty": 3}, ...}`. Functions **modify the cart passed in** (there are no globals).

1. `add_item(cart, name, price, qty=1)`:
   - Stores the item under `name.strip().lower()`.
   - If it's already in the cart, adds to `qty` and keeps the original price.
   - `qty < 1` or `price < 0` raises `ValueError`.
2. `remove_item(cart, name, qty=None)`:
   - Removes `qty` units, or the whole line when `qty` is `None`.
   - The line disappears once its quantity reaches 0.
   - Removing an item that isn't in the cart raises `KeyError`.
3. `cart_total(cart)` returns the sum of `price × qty`, rounded to 2 decimals.
4. `format_cart(cart)` returns a multi-line string. Each line is `"<Name> x<qty>: $<line total>"` in insertion order, with the name title-cased and 2 decimals. The last line is `Total: $<total>`. An empty cart gives `Your cart is empty.`
5. `main()` loops, asking:
   - `"Item (or q to quit): "`, stopping on `q`
   - `"Price: "`
   - `"Quantity: "`

   Then it adds the item and finally prints `format_cart(cart)`.

## Example session

```text
Item (or q to quit): apple
Price: 0.5
Quantity: 3
Item (or q to quit): Bread
Price: 2.25
Quantity: 1
Item (or q to quit): q
Apple x3: $1.50
Bread x1: $2.25
Total: $3.75
```

## Stretch goals

- Let the user type `remove apple` at the item prompt.
- Add a discount code that takes 10% off.
- Keep running totals per category with `defaultdict(float)`.
