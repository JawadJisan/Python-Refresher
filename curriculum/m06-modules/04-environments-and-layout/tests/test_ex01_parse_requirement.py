import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_parse_requirement")


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("requests>=2.31", ("requests", ">=2.31")),
        ("fastapi==0.115.0", ("fastapi", "==0.115.0")),
        ("Django", ("django", "")),
        ("pydantic ~= 2.9  # models", ("pydantic", "~=2.9")),
        ("typing_extensions>=4,<5", ("typing_extensions", ">=4,<5")),
    ],
)
def test_parse(line, expected):
    assert ex.parse_requirement(line) == expected


@pytest.mark.parametrize("line", ["", "   ", "# just a comment"])
def test_skip(line):
    assert ex.parse_requirement(line) is None
