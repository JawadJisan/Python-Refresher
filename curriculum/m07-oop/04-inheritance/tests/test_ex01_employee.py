import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_employee")


def test_is_an_employee():
    m = ex.Manager("Ada", 5000)
    assert isinstance(m, ex.Employee)
    assert (m.name, m.salary) == ("Ada", 5000)


def test_bonus():
    assert ex.Manager("Ada", 5000).annual_pay() == pytest.approx(66000)


def test_reports_are_separate():
    a, b = ex.Manager("a", 1), ex.Manager("b", 1)
    a.add_report(ex.Employee("x", 1))
    assert len(a.reports) == 1
    assert b.reports == []
