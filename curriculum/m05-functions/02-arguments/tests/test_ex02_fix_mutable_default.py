from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_fix_mutable_default")


def test_independent_calls():
    assert ex.add_tag("python") == ["python"]
    assert ex.add_tag("js") == ["js"]


def test_appends_to_given_list():
    mine = ["a"]
    assert ex.add_tag("b", mine) is mine
    assert mine == ["a", "b"]
