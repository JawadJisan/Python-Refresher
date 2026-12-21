"""Exercise 3 · Serialize objects with dates"""

import json
from dataclasses import dataclass
from datetime import date


@dataclass
class Task:
    title: str
    due: date
    tags: set


def tasks_to_json(tasks):
    return json.dumps(
        [{"title": t.title, "due": t.due.isoformat(), "tags": sorted(t.tags)} for t in tasks]
    )


def tasks_from_json(text):
    return [
        Task(item["title"], date.fromisoformat(item["due"]), set(item["tags"]))
        for item in json.loads(text)
    ]
