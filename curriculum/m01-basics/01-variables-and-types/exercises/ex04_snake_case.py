"""Exercise 4 · Rename to snake_case

These functions were written with JavaScript habits (like the old
`variable.py`). Rename BOTH functions and ALL their variables to
Python-style snake_case. Keep the behavior exactly the same.

    getFullName  ->  get_full_name
    isAdult      ->  is_adult
"""


def getFullName(firstName, lastName):
    fullName = firstName + " " + lastName
    return fullName


def isAdult(userAge):
    isOldEnough = userAge >= 18
    return isOldEnough
