"""Exercise 3 · Floats and pytest.approx"""

import pytest


def check_average(average):
    assert average([1, 2]) == pytest.approx(1.5)  # catches //
    assert average([0.1, 0.2]) == pytest.approx(0.15)
    assert average([4]) == pytest.approx(4)  # catches len + 1
    with pytest.raises(ValueError):
        average([])
