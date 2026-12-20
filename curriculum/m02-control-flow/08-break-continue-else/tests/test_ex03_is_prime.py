import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_is_prime")


@pytest.mark.parametrize("n", [2, 3, 5, 13, 97, 7919])
def test_primes(n):
    assert ex.is_prime(n) is True


@pytest.mark.parametrize("n", [-7, 0, 1, 4, 9, 15, 7917])
def test_not_primes(n):
    assert ex.is_prime(n) is False
