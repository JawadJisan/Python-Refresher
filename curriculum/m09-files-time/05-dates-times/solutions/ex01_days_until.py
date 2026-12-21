"""Exercise 1 · Days until"""

from datetime import date


def days_until(today, month, day):
    target = date(today.year, month, day)
    if target < today:
        target = date(today.year + 1, month, day)
    return (target - today).days
