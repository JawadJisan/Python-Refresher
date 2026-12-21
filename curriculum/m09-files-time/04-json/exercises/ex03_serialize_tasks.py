"""Exercise 3 · Serialize objects with dates

A task has a title, a due date and a set of tags:

    Task("Ship M9", date(2026, 12, 24), {"python", "course"})

JSON has no dates and no sets. Write:

- `tasks_to_json(tasks)` -> a JSON string: a list of objects with keys
  "title", "due" (ISO format "2026-12-24") and "tags" (a SORTED list).
- `tasks_from_json(text)` -> a list of Task objects, with `due` turned back
  into a `date` and `tags` back into a set.

A round trip must give equal tasks: tasks_from_json(tasks_to_json(ts)) == ts
(Hint: date.isoformat() and date.fromisoformat().)
"""

import json
from dataclasses import dataclass
from datetime import date


@dataclass
class Task:
    title: str
    due: date
    tags: set


def tasks_to_json(tasks):
    # TODO
    pass


def tasks_from_json(text):
    # TODO
    pass
