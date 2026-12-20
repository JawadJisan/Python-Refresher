from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_freeze")


def test_freeze_to_dict():
    text = "httpx==0.28.1\nPyYAML==6.0.2\n\n-e ./mypkg\n"
    assert ex.freeze_to_dict(text) == {"httpx": "0.28.1", "pyyaml": "6.0.2"}


def test_freeze_empty():
    assert ex.freeze_to_dict("") == {}


def test_outdated():
    installed = {"httpx": "0.27.0", "pyyaml": "6.0.2", "local": "1.0"}
    latest = {"httpx": "0.28.1", "pyyaml": "6.0.2", "fastapi": "1.0"}
    assert ex.outdated(installed, latest) == ["httpx"]
