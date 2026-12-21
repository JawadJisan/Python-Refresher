import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_cases")


def word_count(text, *, lower=True, strip=".,!?", split=str.split, repeat=True):
    counts = {}
    for raw in split(text):
        word = raw.strip(strip)
        word = word.lower() if lower else word
        if word:
            counts[word] = counts.get(word, 0) + 1 if repeat else 1
    return counts


def test_enough_cases():
    assert len(ex.CASES) >= 4, "write at least 4 cases"


@pytest.mark.parametrize(("text", "expected"), ex.CASES)
def test_word_count(text, expected):
    assert word_count(text) == expected


MUTANTS = {
    "case-sensitive": dict(lower=False),
    "keeps punctuation": dict(strip=""),
    "splits on one space": dict(split=lambda t: t.split(" ")),
    "counts once": dict(repeat=False),
}


@pytest.mark.parametrize("name", MUTANTS)
def test_cases_catch_mutant(name):
    caught = any(word_count(text, **MUTANTS[name]) != expected for text, expected in ex.CASES)
    assert caught, f"none of your cases notices the bug: {name}"
