from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_count_vowels")


def test_python():
    assert ex.count_vowels("Python") == 1


def test_mixed_case():
    assert ex.count_vowels("AEIOU aeiou") == 10


def test_empty():
    assert ex.count_vowels("") == 0
