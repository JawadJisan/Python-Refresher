"""Exercise 2 · Inject the clock"""

from datetime import datetime


def greeting(clock=datetime.now):
    hour = clock().hour
    if hour < 12:
        return "Good morning"
    if hour < 18:
        return "Good afternoon"
    return "Good evening"


def is_weekend(clock=datetime.now):
    return clock().weekday() >= 5  # Monday is 0, Saturday 5, Sunday 6
