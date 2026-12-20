from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_first_truthy")


def test_skips_falsy():
    assert ex.first_truthy("", 0, "x") == "x"


def test_returns_the_value_not_a_bool():
    assert ex.first_truthy([], [1], [2]) == [1]


def test_first_wins():
    assert ex.first_truthy("a", "b", "c") == "a"


def test_all_falsy_gives_none():
    assert ex.first_truthy(0, "", []) is None
