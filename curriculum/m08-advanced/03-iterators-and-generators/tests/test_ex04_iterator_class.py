from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_iterator_class")


def test_loop():
    assert list(ex.Countdown(3)) == [3, 2, 1]


def test_reusable():
    c = ex.Countdown(2)
    assert list(c) == [2, 1]
    assert list(c) == [2, 1]


def test_works_with_builtins():
    assert sum(ex.Countdown(4)) == 10
    assert max(ex.Countdown(5)) == 5
