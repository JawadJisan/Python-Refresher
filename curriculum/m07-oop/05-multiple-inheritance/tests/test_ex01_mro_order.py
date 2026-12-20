from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_mro_order")


def test_mro_names():
    assert ex.mro_names(ex.Family) == ["Family", "Person", "object"]


def test_prediction():
    assert (
        ex.EXPECTED
        == ex.mro_names(ex.Student)
        == [
            "Student",
            "Family",
            "School",
            "Person",
            "Sports",
            "object",
        ]
    )
