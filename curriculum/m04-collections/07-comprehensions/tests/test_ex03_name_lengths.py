from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_name_lengths")


def test_strips_and_skips_empty():
    assert ex.name_lengths(["Ada", " Bo ", ""]) == {"Ada": 3, "Bo": 2}


def test_returns_dict():
    assert ex.name_lengths([]) == {}
