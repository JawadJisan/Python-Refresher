"""Exercise 1 · Your first dataclass"""

from dataclasses import dataclass, field


@dataclass
class Book:
    title: str
    author: str
    pages: int
    tags: list[str] = field(default_factory=list)

    def is_long(self):
        return self.pages > 300
