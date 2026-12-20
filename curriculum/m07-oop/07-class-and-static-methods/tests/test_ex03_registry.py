from pyrefresh_testing import load_exercise


def test_counts():
    ex = load_exercise(__file__, "ex03_registry")
    assert ex.Session.active() == 0
    a, b = ex.Session("ada"), ex.Session("bo")
    assert ex.Session.active() == 2
    a.close()
    a.close()
    assert ex.Session.active() == 1
    b.close()
    assert ex.Session.open_count == 0
