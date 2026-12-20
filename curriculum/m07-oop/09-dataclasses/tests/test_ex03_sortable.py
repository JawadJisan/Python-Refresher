from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_sortable")


def test_sorting():
    T = ex.Task
    assert sorted([T(2, "b"), T(1, "z"), T(2, "a")]) == [T(1, "z"), T(2, "a"), T(2, "b")]


def test_done_not_compared():
    assert ex.Task(1, "a", done=True) == ex.Task(1, "a")


def test_next_task():
    T = ex.Task
    assert ex.next_task([T(2, "b"), T(1, "z", done=True), T(2, "a")]) == T(2, "a")
    assert ex.next_task([T(1, "x", done=True)]) is None
