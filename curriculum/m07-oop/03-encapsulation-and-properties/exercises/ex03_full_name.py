"""Exercise 3 · A property with a setter that splits

Write `Person(first, last)` with a `full_name` property:

    p = Person("Ada", "Lovelace")
    p.full_name                 -> "Ada Lovelace"
    p.full_name = "Grace Hopper"   sets first="Grace", last="Hopper"
    p.full_name = "Cher"           raises ValueError (need first AND last)

Split on the first space only, so "Mary Ann Evans" -> first "Mary", last "Ann Evans".
"""


class Person:
    pass  # TODO
