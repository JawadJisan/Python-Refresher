from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_merge_settings")


def test_overrides_and_skips_none():
    result = ex.merge_settings({"theme": "light", "font": 14}, {"font": 18, "theme": None})
    assert result == {"theme": "light", "font": 18}


def test_new_keys_added():
    assert ex.merge_settings({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}


def test_inputs_untouched():
    defaults, overrides = {"a": 1}, {"a": 2}
    ex.merge_settings(defaults, overrides)
    assert defaults == {"a": 1}
    assert overrides == {"a": 2}


def test_false_and_zero_are_real_values():
    assert ex.merge_settings({"debug": True, "n": 5}, {"debug": False, "n": 0}) == {
        "debug": False,
        "n": 0,
    }
