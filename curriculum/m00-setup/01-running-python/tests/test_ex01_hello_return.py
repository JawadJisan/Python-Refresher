from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_hello_return")


def test_returns_the_greeting():
    assert ex.hello() == "Hello, Python!"


def test_does_not_print(capsys):
    ex.hello()
    assert capsys.readouterr().out == "", "hello() should return the text, not print it"
