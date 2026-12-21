"""Alarm clock: see SPEC.md for the details."""

import time as clock_time
from datetime import datetime, time, timedelta


def parse_alarm(text):
    parts = text.strip().split(":")
    if len(parts) not in (2, 3) or not all(p.isdigit() for p in parts):
        return None
    if any(len(p) != 2 for p in parts[1:]) or not 1 <= len(parts[0]) <= 2:
        return None
    try:
        return time(*map(int, parts))
    except ValueError:  # e.g. 24:00 or 07:60
        return None


def next_alarm(now, alarm):
    target = datetime.combine(now.date(), alarm)
    if target <= now:
        target += timedelta(days=1)
    return target


def format_remaining(delta):
    seconds = max(0, int(delta.total_seconds()))
    hours, rest = divmod(seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"


def run_alarm(target, clock=datetime.now, sleep=clock_time.sleep):
    while (now := clock()) < target:
        print(f"\r⏰ {format_remaining(target - now)} left", end="", flush=True)
        sleep(1)
    print(f"\r⏰ Wake up! It's {target:%H:%M:%S}\a")


def main(clock=datetime.now, sleep=clock_time.sleep):
    while (alarm := parse_alarm(input("Set alarm (HH:MM or HH:MM:SS): "))) is None:
        print("Use HH:MM, e.g. 07:30.")
    now = clock()
    target = next_alarm(now, alarm)
    print(f"Alarm set for {target:%H:%M:%S} (in {format_remaining(target - now)})")
    run_alarm(target, clock, sleep)


if __name__ == "__main__":
    main()
