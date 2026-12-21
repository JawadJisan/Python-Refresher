# Alarm clock: step by step

Test as you go: `uv run pytest curriculum/m09-files-time/projects/alarm-clock`

### Step 1 · Parse the time
Split on `:` and check you got 2 or 3 parts, that every part is digits, and that minutes and seconds have exactly 2 digits. Then let `time(...)` check the ranges: it raises `ValueError` for `time(24, 0)`.
```python
parts = text.strip().split(":")
...
try:
    return time(*map(int, parts))
except ValueError:
    return None
```

### Step 2 · Today or tomorrow?
`datetime.combine(now.date(), alarm)` gives today's alarm. If that's not after `now`, add `timedelta(days=1)`.

### Step 3 · Format what's left
The same `divmod` pattern as lesson 5's `format_duration`, without days: `hours, rest = divmod(seconds, 3600)`.

### Step 4 · Why `clock` and `sleep` are parameters
A real alarm takes hours, but a test must finish in milliseconds. So `run_alarm` asks *its parameters* for the time:
```python
def run_alarm(target, clock=datetime.now, sleep=time.sleep):
    while (now := clock()) < target:
        print(f"\r⏰ {format_remaining(target - now)} left", end="", flush=True)
        sleep(1)
```
In production the defaults are used. In the tests, `sleep` just moves a fake clock forward by one second. This is **dependency injection**, the same idea as passing `rng` in the M5 games, and it's how you'll test code that calls an LLM in M11–M12.

### Step 5 · `main`
Loop on `input` until `parse_alarm` gives a time, compute `next_alarm(clock(), alarm)`, print the summary line, and call `run_alarm(target, clock, sleep)`.

> `\r` moves the cursor back to the start of the line, so each countdown line overwrites the last. It works in a real terminal. The browser playground prints the lines one after another, and its `time.sleep` doesn't really wait, so run the real thing locally: `uv run python curriculum/m09-files-time/projects/alarm-clock/solution/alarm_clock.py`.
