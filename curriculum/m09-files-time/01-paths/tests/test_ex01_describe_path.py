from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_describe_path")


def test_nested():
    assert ex.describe("reports/2026/sales.final.csv") == {
        "name": "sales.final.csv",
        "stem": "sales.final",
        "suffix": ".csv",
        "parent": "reports/2026",
    }


def test_no_suffix():
    assert ex.describe("README") == {
        "name": "README",
        "stem": "README",
        "suffix": "",
        "parent": ".",
    }
