import pytest

from pyrefresh_testing import load_exercise

ct = load_exercise(__file__, "countdown_timer")


@pytest.mark.parametrize(
    ("seconds", "text"),
    [(0, "00:00:00"), (9, "00:00:09"), (75, "00:01:15"), (3661, "01:01:01"), (86399, "23:59:59")],
)
def test_format_time(seconds, text):
    assert ct.format_time(seconds) == text


def test_countdown_prints_and_sleeps(capsys):
    naps = []
    ct.countdown(3, sleep=naps.append)
    assert capsys.readouterr().out == "00:00:03\n00:00:02\n00:00:01\nTIME'S UP!\n"
    assert naps == [1, 1, 1]


def test_countdown_zero(capsys):
    naps = []
    ct.countdown(0, sleep=naps.append)
    assert capsys.readouterr().out == "TIME'S UP!\n"
    assert naps == []


def test_main_passes_the_number_to_countdown(monkeypatch):
    # The default sleep=time.sleep was bound when the module loaded, so patching
    # time.sleep now wouldn't help. Replace countdown itself instead.
    calls = []
    monkeypatch.setattr("builtins.input", lambda prompt="": "2")
    monkeypatch.setattr(ct, "countdown", lambda seconds, **kwargs: calls.append(seconds))
    ct.main()
    assert calls == [2]
