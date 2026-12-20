from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_grade_all_paths")


def test_hot():
    assert ex.describe_temp(35) == "hot"


def test_pleasant():
    assert ex.describe_temp(15) == "pleasant"


def test_cold_is_not_none():
    assert ex.describe_temp(5) == "cold"
    assert ex.describe_temp(-20) == "cold"
