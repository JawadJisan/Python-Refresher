"""Exercise 2 · A settings file

Write two functions:

- `load_settings(path, defaults)` returns a NEW dict: the defaults, overridden by
  whatever is saved in the JSON file at `path`. If the file doesn't exist, or
  holds invalid JSON, just return a copy of the defaults. Never change `defaults`.
- `save_settings(path, settings)` writes the dict as pretty JSON (indent=2,
  sort_keys=True, UTF-8, ensure_ascii=False) and ends the file with a newline.

    defaults = {"theme": "light", "volume": 5}
    file has {"volume": 9}  -> {"theme": "light", "volume": 9}
"""

import json


def load_settings(path, defaults):
    # TODO
    pass


def save_settings(path, settings):
    # TODO
    pass
