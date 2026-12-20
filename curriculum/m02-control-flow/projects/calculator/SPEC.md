---
title: Calculator
summary: A four-function calculator with `match`, friendly errors and tidy number formatting (no more `6.0`).
runtime: browser
skills: [match-case, if/elif, input, raising errors, f-strings]
---

## Goal

Ask for two numbers and an operator, then print the result. Bad input gets a friendly message, not a crash.

## Requirements

1. `calculate(a, op, b)` takes two numbers and an operator string, and returns the result:
   - `"+"`, `"-"`, `"*"`, `"/"`; also accept `"x"` for multiply and `"÷"` for divide.
   - Division by zero raises `ZeroDivisionError`. That's what Python does on its own, so let it.
   - Any other operator raises `ValueError(f"Unknown operator: {op}")`.
   - Use `match`.
2. `format_number(x)` returns the number as a string:
   - whole numbers without a decimal point: `6.0` → `"6"`, `-2.0` → `"-2"`
   - others rounded to at most 4 decimals with trailing zeros removed: `0.1 + 0.2` → `"0.3"`, `2/3` → `"0.6667"`
3. `main()` asks, in this order: `"First number: "`, `"Operator (+ - * /): "`, `"Second number: "`. Then it prints one line:
   - `= <result>` using `format_number`
   - `Can't divide by zero` for division by zero
   - `Unknown operator: <op>` for a bad operator

## Example session

```text
First number: 7
Operator (+ - * /): /
Second number: 2
= 3.5
```

```text
First number: 1
Operator (+ - * /): %
Second number: 2
Unknown operator: %
```

## Stretch goals

- Loop until the user types `q`.
- Support `**` (power) and `//` (floor division).
- Parse a whole expression like `7 * 3` from one line (hint: `.split()`).
