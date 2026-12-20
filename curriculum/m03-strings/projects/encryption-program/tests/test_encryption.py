import string

import pytest

from pyrefresh_testing import load_exercise

enc = load_exercise(__file__, "encryption")


def run_main(monkeypatch, capsys, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    enc.main()
    return capsys.readouterr().out


def test_caesar_keeps_case_and_punctuation():
    assert enc.caesar("Hello, World!", 3) == "Khoor, Zruog!"


def test_caesar_wraps():
    assert enc.caesar("xyz XYZ", 3) == "abc ABC"


@pytest.mark.parametrize("shift", [-3, 29, 0, 26, -55])
def test_caesar_round_trip(shift):
    msg = "Attack at dawn, 2026!"
    assert enc.caesar(enc.caesar(msg, shift), -shift) == msg


def test_caesar_large_shift():
    assert enc.caesar("abc", 29) == enc.caesar("abc", 3)


def test_make_key_is_a_permutation():
    key = enc.make_key(42)
    assert len(key) == 26
    assert sorted(key) == list(string.ascii_lowercase)


def test_make_key_is_reproducible():
    assert enc.make_key(7) == enc.make_key(7)
    assert enc.make_key(7) != enc.make_key(8)


def test_substitute_maps_letters_and_keeps_case():
    key = "qwertyuiopasdfghjklzxcvbnm"
    assert enc.substitute("Ab, c!", key) == "Qw, e!"


def test_substitute_round_trip():
    key = enc.make_key(1)
    msg = "The Quick Brown Fox."
    assert enc.unsubstitute(enc.substitute(msg, key), key) == msg


def test_main_encrypts(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, "E", "Attack at dawn!", "13")
    assert out == "Result: Nggnpx ng qnja!\n"


def test_main_decrypts_and_reprompts(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, "x", "d", "Khoor", "3")
    assert out == "Please type e or d.\nResult: Hello\n"
