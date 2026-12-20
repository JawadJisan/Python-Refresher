import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_to_bool")


@pytest.mark.parametrize("text", ["true", "yes", "y", "1", "  YES ", "True"])
def test_truthy_words(text):
    assert ex.to_bool(text) is True


@pytest.mark.parametrize("text", ["false", "no", "n", "0", " No", "FALSE"])
def test_falsy_words(text):
    assert ex.to_bool(text) is False


@pytest.mark.parametrize("text", ["maybe", "", "2"])
def test_rejects_other_text(text):
    with pytest.raises(ValueError):
        ex.to_bool(text)
