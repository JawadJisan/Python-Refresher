import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_http_status")


@pytest.mark.parametrize(
    ("code", "text"),
    [
        (200, "success"),
        (201, "success"),
        (301, "redirect"),
        (302, "redirect"),
        (401, "denied"),
        (403, "denied"),
        (404, "not found"),
        (500, "unknown"),
        (418, "unknown"),
    ],
)
def test_status_text(code, text):
    assert ex.status_text(code) == text
