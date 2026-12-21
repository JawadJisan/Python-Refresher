"""Exercise 3 · Meeting across time zones

Write `convert_meeting(text, from_hours, to_hours)`:

- `text` is a local time like "2026-12-21 09:30" in a zone that is
  `from_hours` ahead of UTC (Dhaka is +6, New York in winter is -5).
- Return the same moment as a string in the `to_hours` zone, same format.

    convert_meeting("2026-12-21 09:30", 6, -5) -> "2026-12-20 22:30"
    convert_meeting("2026-12-21 09:30", 6, 0)  -> "2026-12-21 03:30"

Also write `to_utc_iso(text, from_hours)` that returns the moment as an ISO
string in UTC, the way you'd store it or send it to an API:

    to_utc_iso("2026-12-21 09:30", 6) -> "2026-12-21T03:30:00+00:00"

(Hint: strptime, then .replace(tzinfo=timezone(timedelta(hours=...))), then .astimezone(...).
Fixed offsets keep this working on Windows without tzdata.)
"""

from datetime import datetime, timedelta, timezone

FORMAT = "%Y-%m-%d %H:%M"


def convert_meeting(text, from_hours, to_hours):
    # TODO
    pass


def to_utc_iso(text, from_hours):
    # TODO
    pass
