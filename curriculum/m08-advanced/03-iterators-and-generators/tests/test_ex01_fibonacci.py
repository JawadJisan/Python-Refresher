import inspect

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fibonacci")


def test_is_generator():
    assert inspect.isgeneratorfunction(ex.fibonacci)


def test_first_values():
    gen = ex.fibonacci()
    assert [next(gen) for _ in range(5)] == [0, 1, 1, 2, 3]


def test_first_n():
    assert ex.first_n(7) == [0, 1, 1, 2, 3, 5, 8]
    assert ex.first_n(0) == []
