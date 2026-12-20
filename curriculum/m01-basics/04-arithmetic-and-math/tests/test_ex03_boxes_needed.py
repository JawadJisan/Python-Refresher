from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_boxes_needed")


def test_partial_box_counts():
    assert ex.boxes_needed(10, 4) == 3


def test_exact_fit():
    assert ex.boxes_needed(8, 4) == 2


def test_nothing_to_pack():
    assert ex.boxes_needed(0, 4) == 0


def test_returns_int():
    assert type(ex.boxes_needed(10, 4)) is int
