"""Weather CLI: see SPEC.md for the details."""

import argparse
from dataclasses import dataclass

import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
CURRENT = "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code"

TABLE = {
    (0,): "Clear sky",
    # TODO: the rest of the table from SPEC.md
}


@dataclass
class Place:
    name: str
    country: str
    lat: float
    lon: float


def http_get_json(url, params):
    # TODO
    pass


def find_place(city, get_json):
    # TODO
    pass


def current_weather(place, units, get_json):
    # TODO
    pass


def describe(code):
    # TODO
    pass


def format_report(place, data):
    # TODO
    pass


def main(argv=None, get_json=http_get_json):
    # TODO
    pass


if __name__ == "__main__":
    raise SystemExit(main())
