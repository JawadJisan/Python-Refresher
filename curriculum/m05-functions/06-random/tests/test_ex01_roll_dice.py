import random

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_roll_dice")


def test_count_and_range():
    rolls = ex.roll_dice(200, rng=random.Random(1))
    assert len(rolls) == 200
    assert set(rolls) == {1, 2, 3, 4, 5, 6}


def test_uses_the_given_rng():
    assert ex.roll_dice(5, rng=random.Random(42)) == ex.roll_dice(5, rng=random.Random(42))


def test_sides():
    assert all(1 <= r <= 20 for r in ex.roll_dice(100, sides=20, rng=random.Random(3)))


def test_zero():
    assert ex.roll_dice(0) == []
