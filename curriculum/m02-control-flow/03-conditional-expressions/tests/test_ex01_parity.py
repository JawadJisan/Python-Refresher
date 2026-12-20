import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_parity")


@pytest.mark.parametrize(("n", "expected"), [(4, "even"), (0, "even"), (7, "odd"), (-3, "odd")])
def test_parity(n, expected):
    assert ex.parity(n) == expected
