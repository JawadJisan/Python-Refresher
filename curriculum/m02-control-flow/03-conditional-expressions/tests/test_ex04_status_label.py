from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_status_label")


def test_online_wins():
    assert ex.status_label(True, 99) == "online"


def test_away():
    assert ex.status_label(False, 3) == "away"


def test_offline_at_ten():
    assert ex.status_label(False, 10) == "offline"
