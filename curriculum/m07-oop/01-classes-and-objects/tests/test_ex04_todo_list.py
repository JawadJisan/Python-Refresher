import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_todo_list")


def test_flow():
    t = ex.TodoList("Ada")
    assert t.add("learn OOP") == 0
    assert t.add("build app") == 1
    t.complete(0)
    assert t.pending() == ["build app"]
    assert t.progress() == "1/2 done"


def test_separate_lists():
    a, b = ex.TodoList("a"), ex.TodoList("b")
    a.add("x")
    assert b.pending() == []
    assert b.progress() == "0/0 done"


def test_bad_index():
    with pytest.raises(IndexError):
        ex.TodoList("a").complete(3)
