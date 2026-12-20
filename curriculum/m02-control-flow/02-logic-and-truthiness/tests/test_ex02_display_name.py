import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_display_name")


def test_strips_spaces():
    assert ex.display_name("  Ada ") == "Ada"


@pytest.mark.parametrize("name", ["", "   ", None])
def test_fallback(name):
    assert ex.display_name(name) == "Anonymous"
