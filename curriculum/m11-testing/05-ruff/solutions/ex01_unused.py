"""Exercise 1 · Unused imports and variables (F401, F841)"""


def initials(full_name):
    result = ""
    for part in full_name.split():
        result += part[0].upper() + "."
    return result
