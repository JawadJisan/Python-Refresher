from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_cooperative")


def test_all_attributes():
    s = ex.Student(address="Dhaka", level=9, game="cricket")
    assert (s.address, s.level, s.game) == ("Dhaka", 9, "cricket")


def test_each_parent_once_in_mro_order():
    s = ex.Student(address="Dhaka", level=9, game="cricket")
    assert s.log == ["Family", "School", "Sports"]
