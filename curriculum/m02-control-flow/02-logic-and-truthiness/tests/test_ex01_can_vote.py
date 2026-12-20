from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_can_vote")


def test_adult_citizen():
    assert ex.can_vote(20, True) is True


def test_not_citizen():
    assert ex.can_vote(20, False) is False


def test_too_young():
    assert ex.can_vote(17, True) is False


def test_exactly_18():
    assert ex.can_vote(18, True) is True
