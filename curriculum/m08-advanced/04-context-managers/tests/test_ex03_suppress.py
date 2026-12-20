import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_suppress")


def test_swallows_listed():
    with ex.ignore(KeyError, IndexError) as guard:
        {}["missing"]
    assert isinstance(guard.error, KeyError)


def test_no_error():
    with ex.ignore(KeyError) as guard:
        pass
    assert guard.error is None


def test_subclasses_count():
    with ex.ignore(LookupError) as guard:
        [][1]
    assert isinstance(guard.error, IndexError)


def test_others_propagate():
    with pytest.raises(ValueError), ex.ignore(KeyError):
        raise ValueError("not ignored")
