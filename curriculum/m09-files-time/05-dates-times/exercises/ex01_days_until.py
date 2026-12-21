"""Exercise 1 · Days until

Write `days_until(today, month, day)` that returns how many days are left
until the next `month`/`day` (like a birthday), counting from the `today` date.
If that day is today, return 0. If it already passed this year, count to next year.

    days_until(date(2026, 12, 21), 12, 25) -> 4
    days_until(date(2026, 12, 21), 12, 21) -> 0
    days_until(date(2026, 12, 21), 1, 1)   -> 11
"""

from datetime import date


def days_until(today, month, day):
    # TODO: build this year's date, move it to next year if it's in the past
    pass
