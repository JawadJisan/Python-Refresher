from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_get_path")

CFG = {"db": {"host": "localhost", "port": 5432}, "debug": False}


def test_nested():
    assert ex.get_path(CFG, "db.port") == 5432


def test_top_level():
    assert ex.get_path(CFG, "debug") is False


def test_missing_with_default():
    assert ex.get_path(CFG, "db.user", "root") == "root"


def test_missing_parent():
    assert ex.get_path(CFG, "cache.ttl") is None


def test_path_through_a_non_dict():
    assert ex.get_path(CFG, "db.port.x", "n/a") == "n/a"
