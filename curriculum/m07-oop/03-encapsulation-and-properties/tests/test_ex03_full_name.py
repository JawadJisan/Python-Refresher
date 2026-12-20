import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_full_name")


def test_get():
    assert ex.Person("Ada", "Lovelace").full_name == "Ada Lovelace"


def test_set():
    p = ex.Person("Ada", "Lovelace")
    p.full_name = "Mary Ann Evans"
    assert (p.first, p.last) == ("Mary", "Ann Evans")


def test_reflects_changes():
    p = ex.Person("Ada", "Lovelace")
    p.first = "Augusta"
    assert p.full_name == "Augusta Lovelace"


def test_one_name_rejected():
    with pytest.raises(ValueError):
        ex.Person("a", "b").full_name = "Cher"
