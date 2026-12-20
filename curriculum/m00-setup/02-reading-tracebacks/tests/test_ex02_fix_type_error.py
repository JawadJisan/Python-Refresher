from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_fix_type_error")


def test_age_label():
    assert ex.age_label(30) == "Age: 30"


def test_age_label_zero():
    assert ex.age_label(0) == "Age: 0"
