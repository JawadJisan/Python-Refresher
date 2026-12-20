from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_ranking")


def test_ties_alphabetical():
    assert ex.ranking({"cy": 85, "ada": 90, "bo": 90}) == ["ada", "bo", "cy"]


def test_all_different():
    assert ex.ranking({"a": 1, "b": 3, "c": 2}) == ["b", "c", "a"]


def test_empty():
    assert ex.ranking({}) == []
