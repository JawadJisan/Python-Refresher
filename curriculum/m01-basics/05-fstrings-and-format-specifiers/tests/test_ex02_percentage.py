from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_percentage")


def test_percentage():
    assert ex.percentage(45, 60) == "75.0%"
    assert ex.percentage(1, 3) == "33.3%"
    assert ex.percentage(0, 10) == "0.0%"
