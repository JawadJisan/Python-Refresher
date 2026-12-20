from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_fix_the_class")


def test_constructor():
    lap = ex.Laptop("Dell", 16)
    assert (lap.brand, lap.memory) == ("Dell", 16)


def test_run():
    assert ex.Laptop("Dell", 16).run() == "Running laptop: Dell"


def test_upgrade_changes_the_object():
    lap = ex.Laptop("Dell", 16)
    assert lap.upgrade(16) == 32
    assert lap.memory == 32
