from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_group_totals")

TEXT = """date,category,amount
2026-12-01,food,12.50
2026-12-01,transport,3.20
2026-12-02,food,7.25
2026-12-03,"books, used",15
"""


def test_totals():
    assert ex.totals(TEXT) == {"food": 19.75, "transport": 3.2, "books, used": 15.0}


def test_header_only():
    assert ex.totals("date,category,amount\n") == {}
