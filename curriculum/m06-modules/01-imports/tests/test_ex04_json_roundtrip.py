import json

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_json_roundtrip")


def test_bump():
    assert ex.bump_version('{"name": "app", "version": "1.4.2"}') == (
        '{\n  "name": "app",\n  "version": "1.4.3"\n}'
    )


def test_other_keys_kept():
    out = json.loads(ex.bump_version('{"version": "0.0.9", "private": true}'))
    assert out == {"version": "0.0.10", "private": True}
