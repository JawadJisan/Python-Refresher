import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_check_parse_age")


def make(low=0, high=150, strip=True, number_msg="not a number: {!r}"):
    def parse_age(text):
        raw = text.strip() if strip else text
        if not raw.lstrip("-").isdigit():
            raise ValueError(number_msg.format(text))
        age = int(raw)
        if not low <= age <= high:
            raise ValueError("age must be between 0 and 150")
        return age

    return parse_age


def test_correct_version_passes():
    ex.check_parse_age(make())


@pytest.mark.parametrize(
    "mutant",
    [
        make(high=149),  # off by one at the top
        make(low=1),  # off by one at the bottom
        make(high=10_000),  # no upper limit
        make(strip=False),  # " 7 " is rejected
        make(number_msg="bad input {!r}"),  # wrong message
    ],
    ids=["top", "bottom", "no-limit", "no-strip", "message"],
)
def test_catches_broken_version(mutant):
    with pytest.raises((AssertionError, pytest.fail.Exception, ValueError)):
        ex.check_parse_age(mutant)


def test_does_not_hide_failures_with_try():
    # A check that swallows the errors would pass everything.
    def always_42(text):
        return 42

    with pytest.raises((AssertionError, pytest.fail.Exception)):
        ex.check_parse_age(always_42)
