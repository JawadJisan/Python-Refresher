"""Exercise 1 · Define a contract

Write an abstract base class `Storage(ABC)` with abstract methods
`save(key, value)` and `load(key)`, plus a concrete method
`load_or(key, default)` that returns load(key), or default when load raises
KeyError.

Then write `MemoryStorage(Storage)` that keeps data in a dict.

    Storage()                      -> TypeError
    s = MemoryStorage(); s.save("a", 1); s.load("a") -> 1
    s.load_or("missing", 0)        -> 0
"""

from abc import ABC, abstractmethod


class Storage:
    pass  # TODO


class MemoryStorage:
    pass  # TODO
