import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_fake_client")


@pytest.fixture
def fake(monkeypatch):
    client = ex.FakeWeatherClient({"Dhaka": 31.4, "Lisbon": 18, "Oslo": -3})
    # describe() looks up WeatherClient in its module: replace that name.
    monkeypatch.setattr(ex, "WeatherClient", lambda: client)
    return client


def test_real_client_is_never_used(fake):
    ex.describe("Oslo")


@pytest.mark.parametrize(
    ("city", "expected"),
    [("Dhaka", "Dhaka: 31°C, hot"), ("Lisbon", "Lisbon: 18°C, mild"), ("Oslo", "Oslo: -3°C, cold")],
)
def test_describe(fake, city, expected):
    assert ex.describe(city) == expected


def test_records_calls(fake):
    ex.describe("Oslo")
    ex.describe("Dhaka")
    assert fake.calls == ["Oslo", "Dhaka"]


def test_unknown_city(fake):
    with pytest.raises(LookupError, match="no data for 'Paris'"):
        ex.describe("Paris")
    assert fake.calls == ["Paris"]


def test_fakes_do_not_share_state():
    a = ex.FakeWeatherClient({"X": 1})
    b = ex.FakeWeatherClient({"Y": 2})
    a.current_temp("X")
    assert b.calls == []
