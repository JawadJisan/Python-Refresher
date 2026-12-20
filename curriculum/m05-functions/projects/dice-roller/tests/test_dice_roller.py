import random

import pytest

from pyrefresh_testing import load_exercise

dr = load_exercise(__file__, "dice_roller")


def test_roll():
    values = dr.roll(300, rng=random.Random(2))
    assert len(values) == 300
    assert set(values) == {1, 2, 3, 4, 5, 6}


def test_die_lines_shape():
    for value in range(1, 7):
        lines = dr.die_lines(value)
        assert len(lines) == 5
        assert all(len(line) == 9 for line in lines)
        assert "".join(lines).count("●") == value


def test_die_lines_invalid():
    with pytest.raises(ValueError):
        dr.die_lines(7)


def test_render_side_by_side():
    assert dr.render([2, 5]) == (
        "┌───────┐ ┌───────┐\n"
        "│ ●     │ │ ●   ● │\n"
        "│       │ │   ●   │\n"
        "│     ● │ │ ●   ● │\n"
        "└───────┘ └───────┘"
    )


def test_render_empty():
    assert dr.render([]) == ""


@pytest.mark.parametrize(
    ("text", "expected"), [("3", 3), (" 10 ", 10), ("0", None), ("11", None), ("two", None)]
)
def test_parse_count(text, expected):
    assert dr.parse_count(text) == expected


def test_main(monkeypatch, capsys):
    class Fixed:
        def randint(self, a, b):
            return 4

    replies = iter(["zero", "2"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    dr.main(rng=Fixed())
    out = capsys.readouterr().out
    assert out.startswith("Enter a number from 1 to 10.\n┌───────┐ ┌───────┐\n")
    assert out.endswith("Total: 8\n")
