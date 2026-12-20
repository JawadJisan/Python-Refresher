import json.decoder
import math
import os.path

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_resolve")


def test_function():
    assert ex.resolve("math:sqrt") is math.sqrt


def test_nested_module():
    assert ex.resolve("json.decoder:JSONDecodeError") is json.decoder.JSONDecodeError
    assert ex.resolve("os.path:join") is os.path.join


def test_bad_format():
    with pytest.raises(ValueError):
        ex.resolve("math.sqrt")


def test_missing_module():
    with pytest.raises(ModuleNotFoundError):
        ex.resolve("not_a_module_xyz:thing")
