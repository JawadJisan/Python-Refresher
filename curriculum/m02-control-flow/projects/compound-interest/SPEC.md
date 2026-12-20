---
title: Compound interest
summary: See how money grows. Validate input with while loops, then print a year-by-year table with thousands separators.
runtime: browser
skills: [while loops, for loops, input validation, arithmetic, f-strings]
---

## Goal

Ask for a starting amount, a yearly interest rate and a number of years. Then show how the balance grows each year, and the final balance.

## Requirements

1. `future_value(principal, rate_percent, years, per_year=1)` returns the balance rounded to 2 decimals:
   `principal * (1 + rate_percent / 100 / per_year) ** (per_year * years)`.
   For example, `future_value(1000, 5, 10)` → `1628.89`.
2. `growth_table(principal, rate_percent, years)` returns a list of `(year, balance)` tuples for years `1..years` (compounded yearly, balances rounded to 2 decimals).
3. `ask_positive(prompt)` keeps asking with `input(prompt)` until it gets a number **greater than 0**. After each bad answer it prints `Must be greater than zero.` (for text that isn't a number, print `Please enter a number.`). It returns a `float`.
4. `main()` asks `"Principal: $"`, `"Rate (%): "`, `"Years: "` (all through `ask_positive`; years becomes an `int`). Then it prints one line per year and a final line:

```text
Year 1: $1,050.00
Year 2: $1,102.50
Balance after 2 years: $1,102.50
```

## Example session

```text
Principal: $-5
Must be greater than zero.
Principal: $1000
Rate (%): five
Please enter a number.
Rate (%): 5
Years: 2
Year 1: $1,050.00
Year 2: $1,102.50
Balance after 2 years: $1,102.50
```

## Stretch goals

- Ask how often interest compounds (yearly, monthly, daily) and pass `per_year`.
- Add a monthly deposit.
- Print how many years it takes to double (see the `while` lesson).
