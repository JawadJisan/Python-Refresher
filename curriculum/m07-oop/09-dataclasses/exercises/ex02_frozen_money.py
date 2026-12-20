"""Exercise 2 · A frozen, validated value object

Write a frozen dataclass `Money` with fields amount: float and
currency: str = "USD". In __post_init__:

* raise ValueError if amount is negative
* raise ValueError unless currency is 3 uppercase letters

Because it's frozen it's immutable and hashable:

    Money(5) == Money(5.0)            -> True
    {Money(5): "five"}                -> works as a dict key
    m.amount = 10                     -> FrozenInstanceError (an AttributeError)

Add `add(other)` returning a NEW Money (same currency required, else ValueError).
"""

from dataclasses import dataclass


class Money:  # TODO
    pass
