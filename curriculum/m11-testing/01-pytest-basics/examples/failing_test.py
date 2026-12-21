"""What a failing test looks like: pytest shows both sides of the assert."""

import pytest


def word_lengths(words):
    return [len(w) for w in words if w]      # bug: drops empty strings


def test_keeps_empty_words():
    assert word_lengths(["hi", "", "there"]) == [2, 0, 5]


if __name__ == "__main__":
    code = pytest.main([__file__, "-p", "no:cacheprovider"])
    print(f"\npytest exit code: {code} (1 means a test failed, which is the point here)")
