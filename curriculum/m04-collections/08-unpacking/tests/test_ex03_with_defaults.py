from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_with_defaults")


def test_override():
    assert ex.with_defaults({"font": 18}) == {"theme": "light", "font": 18, "lang": "en"}


def test_extra_key():
    assert ex.with_defaults({"beta": True})["beta"] is True


def test_defaults_not_modified():
    ex.with_defaults({"font": 99})
    assert ex.DEFAULTS["font"] == 14
