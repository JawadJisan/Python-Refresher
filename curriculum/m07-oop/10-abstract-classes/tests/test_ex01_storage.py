import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_storage")


def test_abstract():
    with pytest.raises(TypeError):
        ex.Storage()


def test_memory_storage():
    s = ex.MemoryStorage()
    s.save("a", 1)
    assert s.load("a") == 1
    assert s.load_or("missing", 0) == 0
    assert isinstance(s, ex.Storage)


def test_incomplete_subclass_rejected():
    class Half(ex.Storage):
        def save(self, key, value):
            pass

    with pytest.raises(TypeError):
        Half()
