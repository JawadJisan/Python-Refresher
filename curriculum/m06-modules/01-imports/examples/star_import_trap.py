from datetime import *  # noqa: F403  (this is the trap)
from math import *  # noqa: F403

print(datetime.day)  # noqa: F405  the class attribute, not today's day!
print(datetime.now().day)             # what was meant  # noqa: F405


def pow(a, b):                        # shadows math.pow / builtins.pow ...  # noqa: A001
    return "mine"


print(pow(2, 3))                      # ...and nobody reading the file can tell
