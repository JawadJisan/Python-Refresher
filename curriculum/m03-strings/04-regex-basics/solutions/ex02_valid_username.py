"""Exercise 2 · Valid username"""

import re


def is_valid_username(name):
    return re.fullmatch(r"[A-Za-z]\w{2,15}", name, re.ASCII) is not None
