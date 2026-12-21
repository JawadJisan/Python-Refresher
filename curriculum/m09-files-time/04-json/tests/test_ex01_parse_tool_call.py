import json

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_parse_tool_call")


def call(name, arguments):
    return json.dumps({"name": name, "arguments": json.dumps(arguments)})


def test_parses_both_levels():
    raw = call("get_weather", {"city": "Dhaka", "units": "metric"})
    assert ex.parse_tool_call(raw) == ("get_weather", {"city": "Dhaka", "units": "metric"})


def test_types_survive():
    _, args = ex.parse_tool_call(call("search", {"limit": 3, "exact": True, "after": None}))
    assert args == {"limit": 3, "exact": True, "after": None}


@pytest.mark.parametrize(
    "raw",
    [
        "not json",
        '{"name": "x", "arguments": "{oops"}',
        '{"arguments": "{}"}',
    ],
)
def test_bad_input_raises_value_error(raw):
    with pytest.raises(ValueError):
        ex.parse_tool_call(raw)
