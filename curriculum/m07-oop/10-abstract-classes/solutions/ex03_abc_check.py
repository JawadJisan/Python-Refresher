"""Exercise 3 · Standard-library ABCs"""

from collections.abc import Iterable, Mapping, Sequence


def kind_of(value):
    if isinstance(value, Mapping):
        return "mapping"
    if isinstance(value, str):
        return "text"
    if isinstance(value, Sequence):
        return "sequence"
    if isinstance(value, Iterable):
        return "iterable"
    return "scalar"
