"""Exercise 3 · Ordering for free"""

from dataclasses import dataclass, field


@dataclass(order=True)
class Task:
    priority: int
    title: str
    done: bool = field(default=False, compare=False)


def next_task(tasks):
    return next((task for task in sorted(tasks) if not task.done), None)
