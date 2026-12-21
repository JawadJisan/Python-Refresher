import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_redact")


@pytest.mark.parametrize(
    ("secret", "expected"),
    [
        ("sk-ant-abc123xyz789", "sk-a…z789"),
        ("123456789012", "1234…9012"),
        ("short", "****"),
        ("", ""),
    ],
)
def test_mask(secret, expected):
    assert ex.mask(secret) == expected


def test_redact_every_occurrence():
    key = "sk-ant-abc123xyz789"
    text = f"key={key} retry key={key}"
    assert ex.redact(text, [key]) == "key=sk-a…z789 retry key=sk-a…z789"


def test_longer_secret_first_and_empty_ignored():
    short, long = "abcdefghijkl", "abcdefghijkl-extended-key"
    result = ex.redact(f"{long} and {short}", ["", short, long])
    assert result == "abcd…-key and abcd…ijkl"


def test_no_secrets():
    assert ex.redact("nothing to hide", []) == "nothing to hide"
