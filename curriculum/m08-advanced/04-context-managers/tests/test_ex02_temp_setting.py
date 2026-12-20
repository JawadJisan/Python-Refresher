import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_temp_setting")


def test_restores_old_value():
    config = {"debug": False}
    with ex.temporarily(config, "debug", True) as c:
        assert c is config
        assert config["debug"] is True
    assert config == {"debug": False}


def test_removes_new_key():
    config = {}
    with ex.temporarily(config, "mode", "test"):
        assert config["mode"] == "test"
    assert config == {}


def test_restores_on_error_and_propagates():
    config = {"debug": False}
    with pytest.raises(KeyError), ex.temporarily(config, "debug", True):
        raise KeyError("boom")
    assert config == {"debug": False}
