import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_off_by_one")


@pytest.mark.parametrize(
    ("numbers", "size", "expected"),
    [
        ([1, 2, 3, 4], 2, [3, 5, 7]),
        ([1, 2, 3, 4], 4, [10]),
        ([1, 2, 3, 4], 1, [1, 2, 3, 4]),
        ([1, 2], 3, []),
        ([], 2, []),
    ],
)
def test_window_sums(numbers, size, expected):
    assert ex.window_sums(numbers, size) == expected
