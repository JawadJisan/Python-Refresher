"""Exercise 2 · Minutes to hours and minutes"""


def to_hours_minutes(total_minutes):
    return divmod(total_minutes, 60)


def format_duration(total_minutes):
    hours, minutes = to_hours_minutes(total_minutes)
    return f"{hours}h {minutes}m"
