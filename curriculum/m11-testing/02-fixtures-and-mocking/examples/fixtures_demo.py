"""Parametrize, a yield fixture, tmp_path, capsys and monkeypatch in one file."""

import os

import pytest


def slugify(text):
    return "-".join(text.lower().split())


@pytest.mark.parametrize(
    ("text", "expected"),
    [("Hello World", "hello-world"), ("  many   spaces ", "many-spaces"), ("", "")],
)
def test_slugify(text, expected):
    assert slugify(text) == expected


@pytest.fixture
def notes_file(tmp_path):
    path = tmp_path / "notes.txt"        # a fresh folder for every test
    path.write_text("buy milk\n", encoding="utf-8")
    yield path                           # the test runs here
    print("teardown: tmp_path is cleaned up for you")


def test_reads_notes(notes_file):
    assert notes_file.read_text(encoding="utf-8") == "buy milk\n"


def test_captures_print(capsys):
    print("hello")
    assert capsys.readouterr().out == "hello\n"


def test_env_var_is_restored(monkeypatch):
    monkeypatch.setenv("APP_MODE", "test")
    assert os.environ["APP_MODE"] == "test"   # gone again after this test


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v", "-p", "no:cacheprovider"]))
