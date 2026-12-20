from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_mask_card")


def test_with_spaces():
    assert ex.mask_card("4111 1111 1111 1234") == "************1234"


def test_exactly_four():
    assert ex.mask_card("1234") == "1234"


def test_shorter_than_four():
    assert ex.mask_card("12") == "12"
