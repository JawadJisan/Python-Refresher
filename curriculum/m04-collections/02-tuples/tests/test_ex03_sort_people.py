from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_sort_people")


def test_age_then_name():
    people = [("Ada", 36), ("Bo", 25), ("Al", 36)]
    assert ex.sort_people(people) == [("Bo", 25), ("Ada", 36), ("Al", 36)]


def test_input_unchanged():
    people = [("B", 2), ("A", 1)]
    ex.sort_people(people)
    assert people == [("B", 2), ("A", 1)]


def test_empty():
    assert ex.sort_people([]) == []
