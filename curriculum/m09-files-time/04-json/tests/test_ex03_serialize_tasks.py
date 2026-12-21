import json
from datetime import date

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_serialize_tasks")

TASKS = [
    ex.Task("Ship M9", date(2026, 12, 24), {"python", "course"}),
    ex.Task("Rest", date(2026, 12, 25), set()),
]


def test_to_json_shape():
    data = json.loads(ex.tasks_to_json(TASKS))
    assert data[0] == {"title": "Ship M9", "due": "2026-12-24", "tags": ["course", "python"]}
    assert data[1]["tags"] == []


def test_round_trip():
    back = ex.tasks_from_json(ex.tasks_to_json(TASKS))
    assert back == TASKS
    assert isinstance(back[0].due, date)
    assert isinstance(back[0].tags, set)
