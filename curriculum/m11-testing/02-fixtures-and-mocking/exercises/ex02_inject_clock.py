"""Exercise 2 · Inject the clock

`greeting()` reads the real clock, so a test can only check whatever time
it happens to be. Change it to `greeting(clock=datetime.now)`: it calls
`clock()` instead of `datetime.now()`. Production code keeps calling
greeting(); tests pass a fake clock.

    before 12:00  -> "Good morning"
    before 18:00  -> "Good afternoon"
    otherwise     -> "Good evening"

Then write `is_weekend(clock=datetime.now)` the same way (Saturday or
Sunday -> True).
"""

from datetime import datetime


def greeting():
    # TODO: add a clock parameter and use it
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    if hour < 18:
        return "Good afternoon"
    return "Good evening"


def is_weekend():
    # TODO
    pass
