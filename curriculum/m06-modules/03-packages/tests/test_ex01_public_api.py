import json
import types

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_public_api")


def test_uses_all():
    assert ex.public_names(json) == sorted(json.__all__)


def test_without_all():
    mod = types.ModuleType("demo")
    mod.greet = lambda: "hi"
    mod._helper = lambda: None
    mod.VERSION = "1.0"
    assert ex.public_names(mod) == ["VERSION", "greet"]
