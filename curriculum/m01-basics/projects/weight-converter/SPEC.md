---
title: Weight converter
summary: Convert between kilograms and pounds, with clean input handling and nicely rounded output.
runtime: browser
skills: [input, type casting, arithmetic, f-strings, raising errors]
---

## Goal

Ask for a weight and its unit, and print it converted to the other unit.

## Requirements

1. `KG_PER_LB = 0.45359237` is a module-level constant.
2. `convert_weight(value, unit)`:
   - `unit` is `"kg"` or `"lb"`, case-insensitive with spaces ignored (`" KG "` is fine). Also accept the short forms `"k"` and `"l"`.
   - Returns a pair `(converted_value, target_unit)`, with the value **rounded to 2 decimals** and the unit `"kg"` or `"lb"`.
   - Any other unit raises `ValueError`.
3. `main()` asks `"Weight: "`, then `"Unit (kg/lb): "`, and prints `Your weight is <value> <unit>.` with **exactly 2 decimals**.
   For an unknown unit it prints `Unknown unit: <what they typed>` instead (no crash).

## Example session

```text
Weight: 150
Unit (kg/lb): lb
Your weight is 68.04 kg.
```

```text
Weight: 70
Unit (kg/lb): K
Your weight is 154.32 lb.
```

## Stretch goals

- Add stones (`st`, 1 st = 14 lb) and let the user pick the target unit.
- Reject negative weights with a friendly message.
