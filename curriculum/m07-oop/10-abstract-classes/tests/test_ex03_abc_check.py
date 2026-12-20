import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_abc_check")


@pytest.mark.parametrize(
    ("value", "kind"),
    [
        ({"a": 1}, "mapping"),
        ("hi", "text"),
        ((1, 2), "sequence"),
        ([1], "sequence"),
        (range(3), "sequence"),
        ({1, 2}, "iterable"),
        ((x for x in []), "iterable"),
        (3, "scalar"),
        (None, "scalar"),
    ],
)
def test_kind_of(value, kind):
    assert ex.kind_of(value) == kind
