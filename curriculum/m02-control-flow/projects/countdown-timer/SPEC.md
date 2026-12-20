---
title: Countdown timer
summary: A real ticking countdown with `time.sleep`, HH:MM:SS formatting and a design trick that makes it testable in milliseconds.
runtime: browser
skills: [for/range with a negative step, divmod, f-string padding, time module, dependency injection]
---

## Goal

Ask for a number of seconds and count down to zero once per second, then announce that time is up.

## Requirements

1. `format_time(seconds)` returns `HH:MM:SS` with two digits each: `75` → `"00:01:15"`, `3661` → `"01:01:01"`.
2. `countdown(seconds, sleep=time.sleep)` prints `format_time(s)` for `s` from `seconds` down to `1`, calling `sleep(1)` after each line. Then it prints `TIME'S UP!`.
   - The `sleep` parameter lets the tests pass a fake that doesn't wait. In real use you leave it out.
   - For `seconds <= 0` it just prints `TIME'S UP!`.
3. `main()` asks `"Seconds: "` and calls `countdown` with that whole number.

## Example session

```text
Seconds: 3
00:00:03
00:00:02
00:00:01
TIME'S UP!
```

## Stretch goals

- Accept `mm:ss` input, like `1:30`.
- Overwrite the same line instead of printing a new one: `print(..., end="\r")`. This works in a terminal but not in the browser output panel.
- Ring the terminal bell at the end with `print("\a")`.
