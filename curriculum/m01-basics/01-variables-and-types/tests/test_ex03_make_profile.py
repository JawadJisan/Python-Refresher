from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_make_profile")


def test_values():
    assert ex.make_profile() == ("Ada", 36, 1.65, False, None)


def test_types():
    name, age, height, is_student, nickname = ex.make_profile()
    assert type(name) is str
    assert type(age) is int
    assert type(height) is float
    assert type(is_student) is bool
    assert nickname is None
