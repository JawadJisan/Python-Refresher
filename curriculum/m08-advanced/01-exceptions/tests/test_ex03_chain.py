import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_chain")


def test_ok():
    assert ex.get_setting({"port": "8000"}, "port") == 8000


def test_missing():
    with pytest.raises(ex.ConfigError, match="missing setting: port") as info:
        ex.get_setting({}, "port")
    assert isinstance(info.value.__cause__, KeyError)


def test_not_a_number():
    with pytest.raises(ex.ConfigError, match="setting port must be an integer") as info:
        ex.get_setting({"port": "eighty"}, "port")
    assert isinstance(info.value.__cause__, ValueError)
