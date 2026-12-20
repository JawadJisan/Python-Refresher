from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_quote_block")

FOX = "the quick brown fox jumps over the lazy dog"


def test_wraps_and_prefixes():
    assert ex.quote_block(FOX, 20) == "> the quick brown\n> fox jumps over the\n> lazy dog"


def test_no_line_too_long():
    for line in ex.quote_block(FOX * 3, 30).split("\n"):
        assert line.startswith("> ")
        assert len(line) <= 30


def test_short_text():
    assert ex.quote_block("hi", 40) == "> hi"
