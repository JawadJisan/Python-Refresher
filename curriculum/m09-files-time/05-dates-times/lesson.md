---
title: Dates & times
summary: "`datetime`, `date` and `timedelta`, date arithmetic, `strftime`/`strptime`, naive vs aware datetimes and time zones, plus `time.sleep` and `perf_counter`."
runtime: browser
packages: [tzdata]
requires: [modules/imports, basics/fstrings-and-format-specifiers]
---

## The idea

The `datetime` module has four types you'll use:

```python
from datetime import UTC, date, datetime, time, timedelta, timezone

date(2026, 12, 21)                        # a calendar day
time(7, 30)                               # a time of day (no date)
datetime(2026, 12, 21, 7, 30)             # both
timedelta(days=1, hours=2)                # a duration

now = datetime.now()
tomorrow = now + timedelta(days=1)        # arithmetic just works
(date(2026, 12, 25) - date.today()).days  # subtracting gives a timedelta
```

**Formatting and parsing.** `strftime` = *f*ormat (datetime → str), `strptime` = *p*arse (str → datetime). Both use the same codes:

```python
now.strftime("%Y-%m-%d %H:%M")            # '2026-12-21 07:30'
now.strftime("%a %d %b, %I:%M %p")        # 'Mon 21 Dec, 07:30 AM'
datetime.strptime("21/12/2026", "%d/%m/%Y")
datetime.fromisoformat("2026-12-21T07:30:00+06:00")   # ISO 8601: what APIs send
now.isoformat()                                       # and what you send back
```

**Naive vs aware.** A plain `datetime.now()` is *naive*: it has no time zone, so it just means "local time somewhere". An *aware* datetime carries its offset, and that's what you store and send over APIs:

```python
datetime.now(UTC)                                   # aware, UTC. Store this.
                                                    # (UTC is short for timezone.utc)
dhaka = timezone(timedelta(hours=6))                # a fixed offset
from zoneinfo import ZoneInfo                        # real zones with DST rules
datetime.now(ZoneInfo("Europe/London")).astimezone(ZoneInfo("Asia/Dhaka"))
```

- **Store and compare in UTC; convert to local time only for display.**
- On **Windows**, `ZoneInfo(...)` raises `ZoneInfoNotFoundError` until you install the data: `uv add tzdata`. Linux and macOS have it built in.
- You can't compare or subtract naive and aware datetimes: `TypeError: can't compare offset-naive and offset-aware datetimes`.

**The `time` module** is for the clock, not the calendar: `time.sleep(1.5)` pauses, `time.perf_counter()` measures how long code takes, and `time.time()` gives a Unix timestamp in *seconds* (JS `Date.now()` gives milliseconds).

## JS → Python

| JS | Python |
|---|---|
| `new Date()` | `datetime.now()` (or `datetime.now(UTC)`) |
| `new Date(2026, 11, 21)` (months from 0!) | `datetime(2026, 12, 21)` (months from 1) |
| `Date.now()` (ms) | `time.time()` (seconds, a float) |
| `d.toISOString()` | `d.isoformat()` |
| `new Date(isoString)` | `datetime.fromisoformat(s)` |
| `date-fns format(d, "yyyy-MM-dd")` | `d.strftime("%Y-%m-%d")` |
| `addDays(d, 3)` | `d + timedelta(days=3)` |
| `differenceInDays(a, b)` | `(a - b).days` |
| `await new Promise(r => setTimeout(r, 1000))` | `time.sleep(1)` (blocks) / `await asyncio.sleep(1)` (M10) |
| `performance.now()` | `time.perf_counter()` |

## Examples

[▶ examples/clock.py](examples/clock.py)

## Common mistakes

- **`from datetime import *` then `datetime.day`.** That's an attribute of the *class*, not today's day. Use `datetime.now().day` or `date.today().day`.
- **`import datetime` then `datetime.now()`.** Now `datetime` is the module, so you need `datetime.datetime.now()`. Pick one import style.
- **`timedelta.seconds` is not the total.** `timedelta(days=1, seconds=5).seconds` is `5`. Use `.total_seconds()`.
- **Mixing naive and aware datetimes** raises `TypeError` when you compare or subtract them.
- **`strptime` format mismatches** raise `ValueError: time data '...' does not match format '...'`. `%m` is month and `%M` is minute.
- **Calling `datetime.now()` deep inside functions** makes them impossible to test. Pass `now` in as an argument (the alarm clock project does this).

## Teach it

- Ask "how many days until New Year?" and solve it live with one subtraction.
- Print the same moment as UTC, Dhaka and New York, and ask which one a database should store.
- Show `timedelta(days=1, seconds=5).seconds`, let students guess, then show `.total_seconds()`.
- Time `sum(range(10_000_000))` with `perf_counter()` to show measuring code.
