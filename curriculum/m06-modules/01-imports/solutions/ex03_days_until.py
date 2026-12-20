"""Exercise 3 · Days until a date"""

from datetime import date


def days_until(target, today):
    return (date.fromisoformat(target) - date.fromisoformat(today)).days
