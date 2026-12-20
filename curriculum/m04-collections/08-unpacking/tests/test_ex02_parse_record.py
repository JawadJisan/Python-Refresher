import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_parse_record")


def test_with_spaces():
    assert ex.parse_record("Ada, 36 ,London") == {"name": "Ada", "age": 36, "city": "London"}


@pytest.mark.parametrize("line", ["Ada,36", "Ada,36,London,UK"])
def test_wrong_field_count(line):
    with pytest.raises(ValueError):
        ex.parse_record(line)
