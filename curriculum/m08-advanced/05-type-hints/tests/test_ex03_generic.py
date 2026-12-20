import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_generic")


def test_last():
    assert ex.last([1, 2, 3]) == 3
    assert ex.last([]) is None


def test_generic_parameters():
    assert len(ex.last.__type_params__) == 1
    assert len(ex.Stack.__type_params__) == 1


def test_stack():
    s = ex.Stack[int]()
    s.push(1)
    s.push(2)
    assert len(s) == 2
    assert s.pop() == 2
    s.pop()
    with pytest.raises(IndexError, match="pop from empty stack"):
        s.pop()
