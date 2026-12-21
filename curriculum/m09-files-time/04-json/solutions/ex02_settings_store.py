"""Exercise 2 · A settings file"""

import json
from pathlib import Path


def load_settings(path, defaults):
    try:
        saved = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError, json.JSONDecodeError:
        saved = {}
    return {**defaults, **saved}


def save_settings(path, settings):
    text = json.dumps(settings, indent=2, sort_keys=True, ensure_ascii=False)
    Path(path).write_text(text + "\n", encoding="utf-8")
