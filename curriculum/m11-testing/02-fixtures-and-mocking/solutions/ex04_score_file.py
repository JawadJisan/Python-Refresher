"""Exercise 4 · Code that touches files and env vars"""

import json
import os
from pathlib import Path


def scores_path():
    return Path(os.environ.get("SCORES_FILE", "scores.json"))


def _load():
    path = scores_path()
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_score(name, points):
    scores = _load()
    scores[name] = max(points, scores.get(name, points))
    scores_path().write_text(json.dumps(scores, indent=2), encoding="utf-8")


def print_top(n=3):
    ranked = sorted(_load().items(), key=lambda item: (-item[1], item[0]))
    for place, (name, points) in enumerate(ranked[:n], start=1):
        print(f"{place}. {name} {points}")
