import random
import string

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_password")


@pytest.mark.parametrize("seed", range(20))
def test_rules(seed):
    pw = ex.make_password(8, rng=random.Random(seed))
    assert len(pw) == 8
    assert any(c in string.ascii_lowercase for c in pw)
    assert any(c in string.ascii_uppercase for c in pw)
    assert any(c in string.digits for c in pw)
    assert pw.isalnum()


def test_default_length_secure():
    assert len(ex.make_password()) == 12


def test_too_short():
    with pytest.raises(ValueError):
        ex.make_password(2)
