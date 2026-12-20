from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_clip")


def test_clip():
    assert ex.clip([3, -1, 0, -7, 5]) == [3, 0, 0, 0, 5]


def test_keeps_length():
    assert len(ex.clip([-1] * 10)) == 10
