import re

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_check_slugify")


def correct(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def keeps_case(text):
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")


def keeps_edges(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower())


def no_collapse(text):
    return re.sub(r"[^a-z0-9]", "-", text.lower()).strip("-")


def drops_digits(text):
    return re.sub(r"[^a-z]+", "-", text.lower()).strip("-")


def test_correct_version_passes():
    ex.check_slugify(correct)


@pytest.mark.parametrize("mutant", [keeps_case, keeps_edges, no_collapse, drops_digits])
def test_catches_broken_version(mutant):
    with pytest.raises(AssertionError):
        ex.check_slugify(mutant)
