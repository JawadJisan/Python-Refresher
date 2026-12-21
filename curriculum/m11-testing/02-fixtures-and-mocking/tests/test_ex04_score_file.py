import json
from pathlib import Path

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_score_file")


@pytest.fixture
def scores_file(tmp_path, monkeypatch):
    path = tmp_path / "scores.json"
    monkeypatch.setenv("SCORES_FILE", str(path))
    return path


def test_default_path(monkeypatch):
    monkeypatch.delenv("SCORES_FILE", raising=False)
    assert ex.scores_path() == Path("scores.json")


def test_path_from_env(scores_file):
    assert ex.scores_path() == scores_file


def test_save_creates_file(scores_file):
    ex.save_score("ada", 50)
    assert json.loads(scores_file.read_text(encoding="utf-8")) == {"ada": 50}


def test_keeps_the_higher_score(scores_file):
    ex.save_score("ada", 50)
    ex.save_score("ada", 30)
    ex.save_score("ada", 70)
    assert json.loads(scores_file.read_text(encoding="utf-8")) == {"ada": 70}


def test_print_top(scores_file, capsys):
    for name, points in [("cy", 40), ("ada", 90), ("bo", 90), ("dee", 10)]:
        ex.save_score(name, points)
    ex.print_top(3)
    assert capsys.readouterr().out == "1. ada 90\n2. bo 90\n3. cy 40\n"
