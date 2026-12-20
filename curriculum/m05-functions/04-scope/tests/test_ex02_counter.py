from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_counter")


def test_default():
    c = ex.make_counter()
    assert [c(), c(), c()] == [1, 2, 3]


def test_start_and_step():
    d = ex.make_counter(10, 5)
    assert [d(), d()] == [15, 20]


def test_independent():
    a, b = ex.make_counter(), ex.make_counter()
    a()
    a()
    assert b() == 1
