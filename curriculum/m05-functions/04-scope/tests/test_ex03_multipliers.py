from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_multipliers")


def test_each_function_keeps_its_own_i():
    assert [f(10) for f in ex.make_multipliers(3)] == [0, 10, 20]


def test_empty():
    assert ex.make_multipliers(0) == []
