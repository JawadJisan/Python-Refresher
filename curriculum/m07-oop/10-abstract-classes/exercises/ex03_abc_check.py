"""Exercise 3 · Standard-library ABCs

Use collections.abc to write `kind_of(value)` that returns:

    "mapping"   for dict-like values (Mapping)
    "text"      for str
    "sequence"  for other Sequences (list, tuple, range, ...)
    "iterable"  for other Iterables (set, generator, ...)
    "scalar"    for everything else

    kind_of({"a": 1}) -> "mapping";  kind_of("hi") -> "text"
    kind_of((1, 2))   -> "sequence"; kind_of({1, 2}) -> "iterable"; kind_of(3) -> "scalar"

Order matters: a str IS a Sequence, so check it first.
"""

from collections.abc import Iterable, Mapping, Sequence


def kind_of(value):
    # TODO
    pass
