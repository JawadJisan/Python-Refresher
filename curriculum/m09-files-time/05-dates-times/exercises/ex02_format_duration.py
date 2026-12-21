"""Exercise 2 · Human-friendly durations

Write `format_duration(delta)` that turns a timedelta into a short string:

    timedelta(seconds=9)                    -> "9s"
    timedelta(minutes=5, seconds=9)         -> "5m 09s"
    timedelta(hours=1, minutes=5)           -> "1h 05m 00s"
    timedelta(days=2, hours=3, seconds=1)   -> "2d 3h 00m 01s"

Rules: drop leading zero units, pad minutes and seconds to 2 digits once a
bigger unit is shown, ignore fractions of a second, and raise ValueError for
negative durations.
(Hint: int(delta.total_seconds()) and divmod.)
"""


def format_duration(delta):
    # TODO
    pass
