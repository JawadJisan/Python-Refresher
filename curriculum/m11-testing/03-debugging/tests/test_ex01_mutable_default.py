from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_mutable_default")


def test_each_call_starts_empty():
    assert ex.add_tag("urgent") == ["urgent"]
    assert ex.add_tag("later") == ["later"]


def test_adds_to_given_list():
    tags = ["a"]
    assert ex.add_tag("x", tags) == ["a", "x"]
    assert tags == ["a", "x"]


def test_results_are_independent():
    first = ex.add_tag("one")
    first.append("changed")
    assert ex.add_tag("two") == ["two"]
