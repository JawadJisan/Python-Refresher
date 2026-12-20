from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_alpha_sort")


def test_case_insensitive():
    words = ["banana", "Apple", "cherry", "apricot"]
    assert ex.alpha_sort(words) == ["Apple", "apricot", "banana", "cherry"]


def test_does_not_sort_in_place():
    words = ["b", "A"]
    ex.alpha_sort(words)
    assert words == ["b", "A"]
