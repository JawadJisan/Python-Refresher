from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_has_duplicates")


def test_duplicate():
    assert ex.has_duplicates([1, 2, 3, 2]) is True


def test_unique():
    assert ex.has_duplicates(["a", "b"]) is False


def test_empty():
    assert ex.has_duplicates([]) is False
