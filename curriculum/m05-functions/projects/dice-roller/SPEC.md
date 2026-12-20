---
title: Dice roller
summary: Roll N dice and draw them side by side in ASCII art. Small functions, string building, and a dict of pip patterns.
runtime: browser
skills: [functions, lists of strings, dicts, zip, random]
---

## Goal

Ask how many dice to roll, then draw them next to each other and print the total.

## Requirements

1. `roll(n, rng=random)` returns a list of `n` values in 1–6.
2. `die_lines(value)` returns the **5 lines** of one die as a list of strings, each 9 characters wide:

   ```text
   ┌───────┐
   │ ●   ● │
   │   ●   │
   │ ●   ● │
   └───────┘
   ```

   Use a dict that maps each value to its 3 middle rows. Values outside 1–6 raise `ValueError`.
3. `render(values)` joins the dice side by side, separated by one space. It returns a single string (lines joined by `\n`), or `""` for no dice.
4. `parse_count(text)` returns an int between 1 and 10, or `None`.
5. `main(rng=random)`:
   - Asks `"How many dice? "` until the answer is valid, printing `Enter a number from 1 to 10.` after each bad answer.
   - Prints the dice, then `Total: <sum>`.

## Example

```text
How many dice? 2
┌───────┐ ┌───────┐
│ ●     │ │ ●   ● │
│       │ │   ●   │
│     ● │ │ ●   ● │
└───────┘ └───────┘
Total: 7
```

## Stretch goals

- Support other dice (d4, d8, d20) shown as plain numbers in a box.
- Keep rolling "again?" and show a running histogram with `Counter`.
