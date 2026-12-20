import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_enforce")


@pytest.fixture
def repeat():
    @ex.checked
    def repeat(text: str, times: int, sep=" ", tags: list[str] | None = None) -> str:
        return sep.join([text] * times)

    return repeat


def test_valid(repeat):
    assert repeat("hi", 2) == "hi hi"
    assert repeat(text="a", times=3, sep="-") == "a-a-a"


def test_invalid(repeat):
    with pytest.raises(TypeError, match="times must be int, got '2'"):
        repeat("hi", "2")


def test_unhinted_and_complex_hints_skipped(repeat):
    assert repeat("x", 1, sep=5 * " ", tags="not a list but skipped") == "x"


def test_keeps_name(repeat):
    assert repeat.__name__ == "repeat"
