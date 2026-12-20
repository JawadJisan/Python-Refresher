from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_format_table")


def test_two_rows():
    assert ex.format_table([("Tea", 3.5), ("Coffee", 12)]) == "Tea      3.50\nCoffee  12.00"


def test_widths_follow_the_data():
    table = ex.format_table([("A", 1), ("Long name here", 1234.5)])
    assert table == "A                  1.00\nLong name here  1234.50"


def test_single_row():
    assert ex.format_table([("Tea", 3)]) == "Tea  3.00"
