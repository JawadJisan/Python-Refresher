from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_recent_pages")


def test_revisit_moves_to_front():
    assert ex.recently_viewed(["/", "/a", "/b", "/a", "/c"], 3) == ["/c", "/a", "/b"]


def test_fewer_than_n():
    assert ex.recently_viewed(["/a", "/a"], 5) == ["/a"]


def test_empty():
    assert ex.recently_viewed([], 3) == []
