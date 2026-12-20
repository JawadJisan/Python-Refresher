"""Exercise 2 · Valid username

Write `is_valid_username(name)` that returns True when the whole name:

- is 3 to 16 characters long,
- uses only letters, digits and underscores,
- starts with a letter.

    is_valid_username("ada_99")   -> True
    is_valid_username("9lives")   -> False   (starts with a digit)
    is_valid_username("ab")       -> False   (too short)
    is_valid_username("bad name") -> False

Use re.fullmatch (re.match would accept "ada!!!").
"""

import re


def is_valid_username(name):
    # TODO
    pass
