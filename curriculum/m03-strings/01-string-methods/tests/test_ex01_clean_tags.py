from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_clean_tags")


def test_messy_input():
    assert ex.clean_tags(" Python, AI ,, web ") == ["python", "ai", "web"]


def test_single():
    assert ex.clean_tags("Django") == ["django"]


def test_empty():
    assert ex.clean_tags("") == []
    assert ex.clean_tags(" , ,") == []
