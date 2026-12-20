from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_group_by_length")


def test_groups():
    assert ex.group_by_length(["hi", "yo", "hey", "a"]) == {2: ["hi", "yo"], 3: ["hey"], 1: ["a"]}


def test_plain_dict_returned():
    assert type(ex.group_by_length(["x"])) is dict


def test_empty():
    assert ex.group_by_length([]) == {}
