from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_hashtags")


def test_several():
    text = "Learning #Python and #AI_2026 today! #python"
    assert ex.hashtags(text) == ["python", "ai_2026", "python"]


def test_punctuation_ends_a_tag():
    assert ex.hashtags("#done.") == ["done"]


def test_none():
    assert ex.hashtags("no tags") == []
