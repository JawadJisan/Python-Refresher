from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_sort_by_age")

ADA = {"name": "Ada", "age": 36}
BO = {"name": "Bo", "age": 25}


def test_sorted():
    assert ex.by_age([ADA, BO]) == [BO, ADA]


def test_original_untouched():
    people = [ADA, BO]
    ex.by_age(people)
    assert people == [ADA, BO]
