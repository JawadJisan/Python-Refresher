import pytest
import requests

from pyrefresh_testing import load_exercise

w = load_exercise(__file__, "weather")

GEO = {
    "results": [
        {"name": "Dhaka", "country": "Bangladesh", "latitude": 23.71, "longitude": 90.41, "id": 1}
    ]
}
WEATHER = {
    "current_units": {
        "temperature_2m": "°C",
        "apparent_temperature": "°C",
        "relative_humidity_2m": "%",
        "wind_speed_10m": "km/h",
        "weather_code": "wmo code",
    },
    "current": {
        "temperature_2m": 21.2,
        "apparent_temperature": 22.4,
        "relative_humidity_2m": 64,
        "wind_speed_10m": 3.6,
        "weather_code": 1,
    },
}
REPORT = "Dhaka, Bangladesh\nMainly clear, 21.2°C (feels like 22.4°C)\nHumidity 64% · Wind 3.6 km/h"


class FakeApi:
    """Stands in for http_get_json: answers by URL and records every call."""

    def __init__(self, geo=GEO, weather=WEATHER, error=None):
        self.geo, self.weather, self.error = geo, weather, error
        self.calls = []

    def __call__(self, url, params):
        self.calls.append((url, dict(params)))
        if self.error:
            raise self.error
        return self.geo if "geocoding" in url else self.weather


def test_find_place():
    api = FakeApi()
    assert w.find_place("Dhaka", api) == w.Place("Dhaka", "Bangladesh", 23.71, 90.41)
    url, params = api.calls[0]
    assert url == "https://geocoding-api.open-meteo.com/v1/search"
    assert params["name"] == "Dhaka"


@pytest.mark.parametrize("geo", [{"generationtime_ms": 0.1}, {"results": []}])
def test_find_place_unknown(geo):
    with pytest.raises(LookupError, match="No place called 'Qwxzzy'."):
        w.find_place("Qwxzzy", FakeApi(geo=geo))


def test_find_place_without_country():
    geo = {"results": [{"name": "Atlantis", "latitude": 0, "longitude": 0}]}
    assert w.find_place("Atlantis", FakeApi(geo=geo)).country == ""


def test_current_weather_params():
    api = FakeApi()
    place = w.Place("Dhaka", "Bangladesh", 23.71, 90.41)
    assert w.current_weather(place, "metric", api) == WEATHER
    url, params = api.calls[0]
    assert url == "https://api.open-meteo.com/v1/forecast"
    assert (params["latitude"], params["longitude"]) == (23.71, 90.41)
    assert set(params["current"].split(",")) == {
        "temperature_2m",
        "apparent_temperature",
        "relative_humidity_2m",
        "wind_speed_10m",
        "weather_code",
    }
    assert "temperature_unit" not in params

    w.current_weather(place, "imperial", api)
    _, params = api.calls[1]
    assert params["temperature_unit"] == "fahrenheit"
    assert params["wind_speed_unit"] == "mph"


@pytest.mark.parametrize(
    ("code", "text"),
    [
        (0, "Clear sky"),
        (3, "Overcast"),
        (48, "Fog"),
        (63, "Rain"),
        (77, "Snow"),
        (99, "Thunderstorm"),
        (4, "Unknown"),
    ],
)
def test_describe(code, text):
    assert w.describe(code) == text


def test_format_report():
    assert w.format_report(w.Place("Dhaka", "Bangladesh", 0, 0), WEATHER) == REPORT


def test_format_report_without_country_and_rounding():
    data = {**WEATHER, "current": {**WEATHER["current"], "temperature_2m": 20, "weather_code": 0}}
    lines = w.format_report(w.Place("Atlantis", "", 0, 0), data).splitlines()
    assert lines[0] == "Atlantis"
    assert lines[1] == "Clear sky, 20.0°C (feels like 22.4°C)"


def test_main_with_argument(capsys):
    assert w.main(["Dhaka"], get_json=FakeApi()) == 0
    assert capsys.readouterr().out == REPORT + "\n"


def test_main_asks_when_no_city(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "Dhaka")
    api = FakeApi()
    assert w.main([], get_json=api) == 0
    assert api.calls[0][1]["name"] == "Dhaka"


def test_main_imperial_flag():
    api = FakeApi()
    w.main(["Dhaka", "--units", "imperial"], get_json=api)
    assert api.calls[1][1]["temperature_unit"] == "fahrenheit"


def test_main_unknown_place(capsys):
    assert w.main(["Qwxzzy"], get_json=FakeApi(geo={})) == 1
    assert capsys.readouterr().out == "No place called 'Qwxzzy'.\n"


def test_main_network_error(capsys):
    assert w.main(["Dhaka"], get_json=FakeApi(error=requests.ConnectionError("down"))) == 1
    assert "Couldn't reach the weather service" in capsys.readouterr().out


def test_http_get_json(monkeypatch):
    calls = []

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"ok": True}

    def fake_get(url, **kwargs):
        calls.append((url, kwargs))
        return Response()

    monkeypatch.setattr(requests, "get", fake_get)
    assert w.http_get_json("https://x.test", {"a": 1}) == {"ok": True}
    assert calls[0][1]["params"] == {"a": 1}
    assert calls[0][1].get("timeout")
