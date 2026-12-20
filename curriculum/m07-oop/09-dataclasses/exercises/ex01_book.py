"""Exercise 1 · Your first dataclass

Turn `Book` into a dataclass with fields:

    title: str
    author: str
    pages: int
    tags: list[str]  -> defaults to a NEW empty list for every book

Then add a normal method `is_long()` -> pages > 300.

    Book("Dune", "Herbert", 412) == Book("Dune", "Herbert", 412) -> True
    repr(...) -> "Book(title='Dune', author='Herbert', pages=412, tags=[])"
"""

from dataclasses import dataclass, field


class Book:  # TODO: make it a dataclass
    pass
