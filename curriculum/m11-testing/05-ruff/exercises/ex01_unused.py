"""Exercise 1 · Unused imports and variables (F401, F841)

`initials` works, but Ruff reports unused imports and an unused variable.
Remove every import and variable that isn't used, without changing what
the function returns:

    initials("ada  lovelace") -> "A.L."
    initials("")              -> ""
"""

import json
import os
import sys
from collections import Counter, defaultdict


def initials(full_name):
    parts = full_name.split()
    count = len(parts)
    result = ""
    for part in parts:
        first = part[0]
        result += first.upper() + "."
    return result
