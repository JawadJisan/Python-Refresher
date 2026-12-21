"""Exercise 4 · Code that touches files and env vars

A tiny high-score store. Write:

  scores_path()              -> Path from the SCORES_FILE env var, or
                                Path("scores.json") when it isn't set
  save_score(name, points)   -> adds/updates name in the JSON file at
                                scores_path(); keeps the HIGHER score
                                (creates the file if it doesn't exist)
  print_top(n=3)             -> prints the top n as "1. ada 90" lines,
                                highest first (ties: alphabetical)

The tests use tmp_path and monkeypatch.setenv, so they never touch a real
scores.json, and capsys to read what print_top printed.
"""

import json
import os
from pathlib import Path


def scores_path():
    # TODO
    pass


def save_score(name, points):
    # TODO
    pass


def print_top(n=3):
    # TODO
    pass
