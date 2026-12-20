from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_banner")


def test_hi():
    assert ex.banner("Hi", 10) == "**********\n*   Hi   *\n**********"


def test_every_line_has_the_width():
    for line in ex.banner("Python", 21).split("\n"):
        assert len(line) == 21


def test_text_is_centred():
    assert ex.banner("abc", 9).split("\n")[1] == "*  abc  *"
