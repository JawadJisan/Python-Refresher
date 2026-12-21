"""Weather CLI: see SPEC.md for the details."""

import argparse
from dataclasses import dataclass

import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
CURRENT = "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code"

TABLE = {
    (0,): "Clear sky",
    (1,): "Mainly clear",
    (2,): "Partly cloudy",
    (3,): "Overcast",
    (45, 48): "Fog",
    (51, 53, 55): "Drizzle",
    (61, 63, 65): "Rain",
    (66, 67): "Freezing rain",
    (71, 73, 75, 77): "Snow",
    (80, 81, 82): "Rain showers",
    (85, 86): "Snow showers",
    (95, 96, 99): "Thunderstorm",
}
CODES = {code: text for codes, text in TABLE.items() for code in codes}


@dataclass
class Place:
    name: str
    country: str
    lat: float
    lon: float


def http_get_json(url, params):
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()


def find_place(city, get_json):
    results = get_json(GEO_URL, {"name": city, "count": 1}).get("results") or []
    if not results:
        raise LookupError(f"No place called {city!r}.")
    first = results[0]
    return Place(first["name"], first.get("country", ""), first["latitude"], first["longitude"])


def current_weather(place, units, get_json):
    params = {"latitude": place.lat, "longitude": place.lon, "current": CURRENT}
    if units == "imperial":
        params |= {"temperature_unit": "fahrenheit", "wind_speed_unit": "mph"}
    return get_json(FORECAST_URL, params)


def describe(code):
    return CODES.get(code, "Unknown")


def format_report(place, data):
    now, unit = data["current"], data["current_units"]
    title = f"{place.name}, {place.country}" if place.country else place.name
    return "\n".join(
        [
            title,
            f"{describe(now['weather_code'])}, {now['temperature_2m']:.1f}{unit['temperature_2m']} "
            f"(feels like {now['apparent_temperature']:.1f}{unit['apparent_temperature']})",
            f"Humidity {now['relative_humidity_2m']}{unit['relative_humidity_2m']} · "
            f"Wind {now['wind_speed_10m']} {unit['wind_speed_10m']}",
        ]
    )


def main(argv=None, get_json=http_get_json):
    parser = argparse.ArgumentParser(description="Current weather for a city")
    parser.add_argument("city", nargs="?")
    parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
    args = parser.parse_args(argv)
    city = args.city or input("City: ")
    try:
        place = find_place(city, get_json)
        print(format_report(place, current_weather(place, args.units, get_json)))
    except LookupError as err:
        print(err)
        return 1
    except requests.RequestException:
        print("Couldn't reach the weather service. Try again later.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
