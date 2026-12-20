import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_keyword_only")


def test_defaults():
    assert ex.format_price(3.5) == "$3.50"


def test_keywords():
    assert ex.format_price(3.5, currency="EUR ") == "EUR 3.50"
    assert ex.format_price(1234.5678, decimals=0) == "$1235"


def test_positional_flag_rejected():
    with pytest.raises(TypeError):
        ex.format_price(5, "EUR")
