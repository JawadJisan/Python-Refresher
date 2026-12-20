"""Exercise 3 · Ordering for free

Write a dataclass `Task` with `order=True` so tasks sort by priority first,
then by title. Fields, in this order:

    priority: int
    title: str
    done: bool = False   -> must NOT take part in comparisons
                            (hint: field(default=False, compare=False))

Then `next_task(tasks)` returns the first not-done task in sorted order, or None.

    next_task([Task(2, "b"), Task(1, "z", done=True), Task(2, "a")]) -> Task(2, "a")
"""

from dataclasses import dataclass, field


def next_task(tasks):
    # TODO
    pass
