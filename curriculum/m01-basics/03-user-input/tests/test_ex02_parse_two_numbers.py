from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_parse_two_numbers")


def test_simple():
    assert ex.parse_two_numbers("3 4") == (3, 4)


def test_messy_whitespace_and_negative():
    assert ex.parse_two_numbers("  10   -2 ") == (10, -2)
