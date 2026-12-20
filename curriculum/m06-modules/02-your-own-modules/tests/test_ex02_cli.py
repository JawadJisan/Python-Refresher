import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_cli")


def test_default(capsys):
    assert ex.main(["Ada"]) == "Hello, Ada!"
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_greeting_option():
    assert ex.main(["Ada", "--greeting", "Hi"]) == "Hi, Ada!"


def test_shout_flag():
    assert ex.main(["--shout", "Ada"]) == "HELLO, ADA!"


def test_missing_name_exits():
    with pytest.raises(SystemExit):
        ex.main([])
