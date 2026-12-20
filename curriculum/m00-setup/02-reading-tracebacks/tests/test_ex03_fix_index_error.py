from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_fix_index_error")


def test_last_of_three():
    assert ex.last_item(["a", "b", "c"]) == "c"


def test_last_of_one():
    assert ex.last_item([42]) == 42
