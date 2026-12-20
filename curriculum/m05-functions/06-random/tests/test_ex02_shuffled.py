import random

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_shuffled")


def test_same_items_new_list():
    items = list(range(20))
    result = ex.shuffled(items, rng=random.Random(5))
    assert sorted(result) == items
    assert result is not items
    assert items == list(range(20))


def test_actually_shuffles():
    assert ex.shuffled(list(range(20)), rng=random.Random(5)) != list(range(20))
