import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_check_average")


def correct(numbers):
    if not numbers:
        raise ValueError("no numbers")
    return sum(numbers) / len(numbers)


def floor_division(numbers):
    if not numbers:
        raise ValueError("no numbers")
    return sum(numbers) // len(numbers)


def off_by_one(numbers):
    if not numbers:
        raise ValueError("no numbers")
    return sum(numbers) / (len(numbers) + 1)


def zero_for_empty(numbers):
    return sum(numbers) / len(numbers) if numbers else 0


def test_correct_version_passes():
    ex.check_average(correct)


@pytest.mark.parametrize("mutant", [floor_division, off_by_one, zero_for_empty])
def test_catches_broken_version(mutant):
    with pytest.raises((AssertionError, pytest.fail.Exception)):
        ex.check_average(mutant)


def test_uses_approx_for_floats():
    # sum / len gives 0.15000000000000002 here; == 0.15 would wrongly fail.
    def tiny_float_noise(numbers):
        return correct(numbers) + 1e-12

    ex.check_average(tiny_float_noise)
