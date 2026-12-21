"""Exercise 3 · Meeting across time zones"""

from datetime import UTC, datetime, timedelta, timezone

FORMAT = "%Y-%m-%d %H:%M"


def _aware(text, hours):
    return datetime.strptime(text, FORMAT).replace(tzinfo=timezone(timedelta(hours=hours)))


def convert_meeting(text, from_hours, to_hours):
    moment = _aware(text, from_hours).astimezone(timezone(timedelta(hours=to_hours)))
    return moment.strftime(FORMAT)


def to_utc_iso(text, from_hours):
    return _aware(text, from_hours).astimezone(UTC).isoformat()
