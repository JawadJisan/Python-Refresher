---
title: Alarm clock
summary: A terminal alarm clock with a live countdown. Parsing times, "today or tomorrow?" date arithmetic, formatting durations, and the trick that makes time-based code testable, which is passing the clock in.
runtime: browser
skills: [datetime, timedelta, time.sleep, parsing input, dependency injection]
---

## Goal

Ask for an alarm time, count down every second on one line, then ring.

```text
Set alarm (HH:MM or HH:MM:SS): 7:30
Alarm set for 07:30:00 (in 08:12:44)
⏰ 08:12:43 left
...
⏰ Wake up! It's 07:30:00
```

## Requirements

1. `parse_alarm(text)` returns a `datetime.time`, or `None` if the text is invalid.
   Accept `H:MM`, `HH:MM` and `HH:MM:SS`, ignoring surrounding spaces. Hours 0–23, minutes and seconds 0–59.
   `"7:30"` → `time(7, 30)`, `"23:59:59"` → `time(23, 59, 59)`, and `"24:00"`, `"7"`, `"7:5"`, `"abc"` → `None`.
2. `next_alarm(now, alarm)` returns the next `datetime` at which `alarm` happens: today if it's still ahead of `now`, otherwise tomorrow. An alarm equal to `now` counts as tomorrow.
3. `format_remaining(delta)` returns `HH:MM:SS`. Hours can go past 24, fractions of a second are dropped, and negative values show `00:00:00`.
4. `run_alarm(target, clock=datetime.now, sleep=time.sleep)`:
   - While `clock()` is before `target`, print `"\r⏰ <remaining> left"` (with `end=""` and `flush=True`), then `sleep(1)`.
   - Then print `"\r⏰ Wake up! It's HH:MM:SS"` using the target's time, followed by a bell character `"\a"` and a newline.
5. `main(clock=datetime.now, sleep=time.sleep)`:
   - Asks `"Set alarm (HH:MM or HH:MM:SS): "` until it gets a valid time, printing `Use HH:MM, e.g. 07:30.` after each bad answer.
   - Prints `Alarm set for HH:MM:SS (in <remaining>)` and calls `run_alarm`.

Never call `datetime.now()` or `time.sleep()` directly inside these functions. Use the `clock` and `sleep` parameters, so tests can fake time.

## Stretch goals

- Accept `"in 10m"` or `"in 1h30m"` as well as clock times.
- Snooze: after ringing, ask `Snooze 5 min? [y/N]`.
- Play a real sound with the `playsound3` package (local only).
- Several alarms, kept in a JSON file between runs (lesson 4).
