import itertools

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_chunks")


def test_chunks():
    assert list(ex.chunked(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]
    assert list(ex.chunked([], 3)) == []


def test_lazy_on_infinite_input():
    gen = ex.chunked(itertools.count(), 2)
    assert next(gen) == [0, 1]
    assert next(gen) == [2, 3]


def test_bad_size():
    with pytest.raises(ValueError):
        list(ex.chunked([1], 0))
