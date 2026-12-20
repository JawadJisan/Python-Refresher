import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_is_palindrome")


@pytest.mark.parametrize(
    "text", ["racecar", "A man, a plan, a canal: Panama", "No 'x' in Nixon", "", "7"]
)
def test_palindromes(text):
    assert ex.is_palindrome(text) is True


@pytest.mark.parametrize("text", ["Python", "ab", "palindrome"])
def test_not_palindromes(text):
    assert ex.is_palindrome(text) is False
