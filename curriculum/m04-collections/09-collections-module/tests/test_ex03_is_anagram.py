import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_is_anagram")


@pytest.mark.parametrize(("a", "b"), [("Listen", "Silent"), ("Dormitory", "dirty room"), ("", "")])
def test_anagrams(a, b):
    assert ex.is_anagram(a, b) is True


@pytest.mark.parametrize(("a", "b"), [("abc", "abcc"), ("hello", "world")])
def test_not_anagrams(a, b):
    assert ex.is_anagram(a, b) is False
