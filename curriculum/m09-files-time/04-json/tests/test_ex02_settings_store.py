from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_settings_store")

DEFAULTS = {"theme": "light", "volume": 5}


def test_missing_file_gives_defaults_copy(tmp_path):
    result = ex.load_settings(tmp_path / "none.json", DEFAULTS)
    assert result == DEFAULTS
    assert result is not DEFAULTS


def test_saved_values_override(tmp_path):
    path = tmp_path / "s.json"
    path.write_text('{"volume": 9}', encoding="utf-8")
    assert ex.load_settings(path, DEFAULTS) == {"theme": "light", "volume": 9}
    assert DEFAULTS == {"theme": "light", "volume": 5}


def test_invalid_json_gives_defaults(tmp_path):
    path = tmp_path / "s.json"
    path.write_text("{broken", encoding="utf-8")
    assert ex.load_settings(path, DEFAULTS) == DEFAULTS


def test_save_format_and_round_trip(tmp_path):
    path = tmp_path / "s.json"
    ex.save_settings(path, {"volume": 9, "city": "ঢাকা"})
    assert path.read_text(encoding="utf-8") == '{\n  "city": "ঢাকা",\n  "volume": 9\n}\n'
    assert ex.load_settings(path, DEFAULTS) == {"theme": "light", "volume": 9, "city": "ঢাকা"}
