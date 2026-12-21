import time
from datetime import UTC, date, datetime, timedelta, timezone

today = date.today()
new_year = date(today.year + 1, 1, 1)
print(f"{(new_year - today).days} days until {new_year:%d %B %Y}")

now = datetime.now()
print(now.strftime("%A %d %b %Y, %I:%M %p"))
print(now + timedelta(hours=36, minutes=15))

meeting = datetime.strptime("2026-12-21 09:30", "%Y-%m-%d %H:%M")
print(meeting, "| ISO:", meeting.isoformat())

utc_now = datetime.now(UTC)                         # aware
dhaka = timezone(timedelta(hours=6), "Dhaka")
print("UTC  :", utc_now.strftime("%H:%M %Z"))
print("Dhaka:", utc_now.astimezone(dhaka).strftime("%H:%M %Z"))

try:
    from zoneinfo import ZoneInfo

    new_york = ZoneInfo("America/New_York")
    print("NYC  :", utc_now.astimezone(new_york).strftime("%H:%M %Z"))
except Exception as err:  # ZoneInfoNotFoundError on Windows without tzdata
    print("zoneinfo needs tzdata here:", type(err).__name__)

try:
    print(now < utc_now)
except TypeError as err:
    print("TypeError:", err)

gap = timedelta(days=1, seconds=5)
print(gap.seconds, gap.total_seconds())             # 5 vs 86405.0

start = time.perf_counter()
total = sum(range(5_000_000))
print(f"summed in {time.perf_counter() - start:.3f}s")
