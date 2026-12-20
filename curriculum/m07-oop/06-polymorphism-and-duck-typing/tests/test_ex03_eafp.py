from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_eafp")


class Pen:
    def describe(self):
        return "a pen"


def test_mixed():
    assert ex.describe_all([Pen(), 42, "hi"]) == [
        "a pen",
        "int (no description)",
        "str (no description)",
    ]


def test_empty():
    assert ex.describe_all([]) == []
