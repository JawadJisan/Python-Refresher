"""Exercise 2 · Fix the TypeError

`age_label(30)` should return "Age: 30" but raises
TypeError: can only concatenate str (not "int") to str.

Fix it so it works for any integer age. (JS would quietly coerce; Python won't.)
"""


def age_label(age):
    return "Age: " + age
