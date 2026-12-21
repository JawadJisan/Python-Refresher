from datetime import datetime, time, timedelta

import pytest

from pyrefresh_testing import load_exercise

ac = load_exercise(__file__, "alarm_clock")


class FakeClock:
    """A clock that only moves when sleep() is called, so tests run instantly."""

    def __init__(self, start):
        self.now = start
        self.sleeps = 0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.sleeps += 1
        self.now += timedelta(seconds=seconds)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("7:30", time(7, 30)),
        ("07:30", time(7, 30)),
        (" 23:59:59 ", time(23, 59, 59)),
        ("0:00", time(0, 0)),
        ("24:00", None),
        ("07:60", None),
        ("7", None),
        ("7:5", None),
        ("abc", None),
        ("7:30:", None),
        ("-1:30", None),
        ("", None),
    ],
)
def test_parse_alarm(text, expected):
    assert ac.parse_alarm(text) == expected


def test_next_alarm_later_today():
    now = datetime(2026, 12, 21, 6, 0)
    assert ac.next_alarm(now, time(7, 30)) == datetime(2026, 12, 21, 7, 30)


def test_next_alarm_tomorrow_and_year_rollover():
    assert ac.next_alarm(datetime(2026, 12, 21, 8, 0), time(7, 30)) == datetime(2026, 12, 22, 7, 30)
    assert ac.next_alarm(datetime(2026, 12, 31, 23, 0), time(6, 0)) == datetime(2027, 1, 1, 6, 0)


def test_next_alarm_equal_is_tomorrow():
    now = datetime(2026, 12, 21, 7, 30)
    assert ac.next_alarm(now, time(7, 30)) == datetime(2026, 12, 22, 7, 30)


@pytest.mark.parametrize(
    ("delta", "expected"),
    [
        (timedelta(seconds=5), "00:00:05"),
        (timedelta(hours=8, minutes=12, seconds=44.9), "08:12:44"),
        (timedelta(days=1, hours=2), "26:00:00"),
        (timedelta(seconds=-3), "00:00:00"),
    ],
)
def test_format_remaining(delta, expected):
    assert ac.format_remaining(delta) == expected


def test_run_alarm_counts_down_then_rings(capsys):
    fake = FakeClock(datetime(2026, 12, 21, 7, 29, 57))
    ac.run_alarm(datetime(2026, 12, 21, 7, 30), clock=fake, sleep=fake.sleep)
    out = capsys.readouterr().out
    assert fake.sleeps == 3
    assert out == (
        "\r⏰ 00:00:03 left\r⏰ 00:00:02 left\r⏰ 00:00:01 left\r⏰ Wake up! It's 07:30:00\a\n"
    )


def test_run_alarm_already_due(capsys):
    fake = FakeClock(datetime(2026, 12, 21, 7, 31))
    ac.run_alarm(datetime(2026, 12, 21, 7, 30), clock=fake, sleep=fake.sleep)
    assert fake.sleeps == 0
    assert "Wake up!" in capsys.readouterr().out


def test_main(monkeypatch, capsys):
    fake = FakeClock(datetime(2026, 12, 21, 7, 29, 58))
    replies = iter(["soon", "25:00", "7:30"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    ac.main(clock=fake, sleep=fake.sleep)
    out = capsys.readouterr().out
    assert out.startswith(
        "Use HH:MM, e.g. 07:30.\nUse HH:MM, e.g. 07:30.\nAlarm set for 07:30:00 (in 00:00:02)\n"
    )
    assert out.endswith("Wake up! It's 07:30:00\a\n")
    assert fake.sleeps == 2
