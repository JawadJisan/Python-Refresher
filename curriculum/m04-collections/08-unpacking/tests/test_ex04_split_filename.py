from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_split_filename")


def test_last_dot():
    assert ex.split_filename("photo.final.jpg") == ("photo.final", "jpg")


def test_no_dot():
    assert ex.split_filename("README") == ("README", "")


def test_simple():
    assert ex.split_filename("app.py") == ("app", "py")
