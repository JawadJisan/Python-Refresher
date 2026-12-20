from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex05_initials_set")


def test_unique_uppercase():
    assert ex.initials(["ada", "Al", "bo", ""]) == {"A", "B"}


def test_returns_set():
    assert type(ex.initials([])) is set
