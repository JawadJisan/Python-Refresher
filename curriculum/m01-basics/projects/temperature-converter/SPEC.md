---
title: Temperature converter
summary: Celsius ↔ Fahrenheit with small, testable functions and a tiny CLI on top.
runtime: browser
skills: [functions, arithmetic, f-strings, input]
---

## Goal

Convert a temperature between Celsius and Fahrenheit.

## Requirements

1. `c_to_f(celsius)` returns `celsius * 9 / 5 + 32`.
2. `f_to_c(fahrenheit)` returns `(fahrenheit - 32) * 5 / 9`.
3. `convert(temp, unit)`: `unit` is `"C"` or `"F"` (case-insensitive, spaces ignored). Returns `(converted, other_unit)` with the value **rounded to 1 decimal** and the unit as `"C"` or `"F"`. Other units raise `ValueError`.
4. `main()` asks `"Temperature: "` and `"Unit (C/F): "` and prints e.g. `20.0°C is 68.0°F`. For an unknown unit it prints `Unknown unit: X`.

## Example session

```text
Temperature: 100
Unit (C/F): c
100.0°C is 212.0°F
```

## Stretch goals

- Add Kelvin (`K = C + 273.15`).
- Print a "feels like" label: freezing (< 0 °C), cold, mild, hot (> 30 °C). You'll need if/elif from M2.
