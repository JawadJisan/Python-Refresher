from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_ticket_price")


def test_toddler_free():
    assert ex.ticket_price(4) == 0


def test_child():
    assert ex.ticket_price(5) == 8
    assert ex.ticket_price(17) == 8


def test_student_child_gets_child_price():
    assert ex.ticket_price(16, is_student=True) == 8


def test_adult_student():
    assert ex.ticket_price(30, is_student=True) == 9


def test_senior():
    assert ex.ticket_price(65) == 7


def test_adult():
    assert ex.ticket_price(30) == 12
