import pytest

from pyrefresh_testing import load_exercise


@pytest.fixture
def reg():
    return load_exercise(__file__, "ex03_module_state")  # a fresh module each test


def test_register_and_run(reg):
    reg.register("double", lambda n: n * 2)
    reg.register("add", lambda a, b: a + b)
    assert reg.run("double", 21) == 42
    assert reg.run("add", 2, 3) == 5
    assert reg.names() == ["add", "double"]


def test_duplicate(reg):
    reg.register("x", print)
    with pytest.raises(ValueError, match="x already registered"):
        reg.register("x", print)


def test_unknown(reg):
    with pytest.raises(KeyError):
        reg.run("nope")
