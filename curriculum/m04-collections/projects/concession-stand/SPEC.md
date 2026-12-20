---
title: Concession stand
summary: A cinema snack counter. A menu dict, an order list, and a receipt that counts duplicates with `Counter`.
runtime: browser
skills: [dicts, lists, Counter, string formatting, input loops]
---

## Goal

Show a menu, take an order item by item, then print a receipt with quantities and a total.

## Requirements

1. `MENU` is a dict of item → price:
   `{"popcorn": 3.00, "hotdog": 3.50, "soda": 2.00, "nachos": 4.25, "candy": 1.50, "pretzel": 2.75}`.
2. `format_menu(menu)` returns one line per item: the title-cased name left-aligned in 10 characters, then `$` and the price with 2 decimals, e.g. `Popcorn   $3.00`.
3. `add_to_order(order, text, menu)` normalises `text` (strip + lowercase). If it's on the menu, it appends it to the `order` list and returns `True`. Otherwise it returns `False` and leaves the order unchanged.
4. `order_total(order, menu)` returns the total, rounded to 2 decimals.
5. `receipt(order, menu)` returns:
   - one line per **distinct** item, in order of first appearance: `"<count> x <Name>: $<amount>"`
   - then `Total: $<total>`
   - or `Nothing ordered.` for an empty order.
6. `main()` prints the menu, then loops on `"Select an item (q to finish): "`. Unknown items print `Sorry, we don't have <text>.` At the end it prints the receipt.

## Example session

```text
Popcorn   $3.00
Hotdog    $3.50
...
Select an item (q to finish): popcorn
Select an item (q to finish): Soda
Select an item (q to finish): POPCORN
Select an item (q to finish): pizza
Sorry, we don't have pizza.
Select an item (q to finish): q
2 x Popcorn: $6.00
1 x Soda: $2.00
Total: $8.00
```

## Stretch goals

- Combo deals: popcorn + soda costs $4.50.
- Let the user type `2 popcorn`.
- Apply sales tax and show it on its own line.
