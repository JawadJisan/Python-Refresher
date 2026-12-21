---
title: Weather CLI
summary: A command-line weather report from a real API (Open-Meteo, no key needed). argparse, query params, nested JSON, a lookup table for weather codes, friendly errors, and HTTP code you can test without the network.
runtime: browser
skills: [requests, argparse, JSON APIs, error handling, dependency injection]
---

## Goal

```text
$ uv run python weather.py Dhaka
Dhaka, Bangladesh
Mainly clear, 21.2°C (feels like 22.4°C)
Humidity 64% · Wind 3.6 km/h

$ uv run python weather.py "New York" --units imperial
New York, United States
Overcast, 41.0°F (feels like 35.6°F)
Humidity 70% · Wind 9.4 mp/h

$ uv run python weather.py Qwxzzy
No place called 'Qwxzzy'.
```

Two endpoints, no API key:

- Geocoding: `GET https://geocoding-api.open-meteo.com/v1/search?name=Dhaka&count=1` gives `{"results": [{"name", "country", "latitude", "longitude", ...}]}`, and **no `results` key** when nothing matches.
- Forecast: `GET https://api.open-meteo.com/v1/forecast` with `latitude`, `longitude`, `current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code` and, for imperial, `temperature_unit=fahrenheit` and `wind_speed_unit=mph`. It returns `{"current": {...}, "current_units": {...}}`.

## Requirements

Every function that talks to the API takes `get_json(url, params)` as a parameter, so tests can pass a fake.

1. `http_get_json(url, params)` is the real one: `requests.get` with `timeout=10`, `raise_for_status()`, then return `.json()`.
2. `find_place(city, get_json)` returns a `Place(name, country, lat, lon)` dataclass for the first result. If the API returns no results, it raises `LookupError(f"No place called {city!r}.")`. A missing `country` becomes `""`.
3. `current_weather(place, units, get_json)` returns the API's whole dict, with the params above. `units` is `"metric"` or `"imperial"`.
4. `describe(code)` turns a WMO weather code into words with this table, and returns `"Unknown"` for anything else:

   | codes | text | codes | text |
   |---|---|---|---|
   | 0 | Clear sky | 61, 63, 65 | Rain |
   | 1 | Mainly clear | 66, 67 | Freezing rain |
   | 2 | Partly cloudy | 71, 73, 75, 77 | Snow |
   | 3 | Overcast | 80, 81, 82 | Rain showers |
   | 45, 48 | Fog | 85, 86 | Snow showers |
   | 51, 53, 55 | Drizzle | 95, 96, 99 | Thunderstorm |

5. `format_report(place, data)` returns the three lines from the example, joined with `\n`, using the units from `data["current_units"]`. Show temperatures with one decimal place. The first line is `"name, country"`, or just `name` when the country is empty.
6. `main(argv=None, get_json=http_get_json)`:
   - Parses `city` (a positional argument, optional) and `--units {metric,imperial}` (default `metric`) with argparse.
   - With no city, asks `"City: "`.
   - Prints the report and returns `0`.
   - For an unknown place, prints the LookupError message and returns `1`.
   - For a network problem (`requests.RequestException`), prints `Couldn't reach the weather service. Try again later.` and returns `1`.

## Stretch goals

- `--days 3` prints a 3-day forecast table (`daily=temperature_2m_max,temperature_2m_min,weather_code`).
- Cache geocoding results in a JSON file (M9) so repeat cities skip the first call.
- Look up several cities concurrently with a thread pool (lesson 1), or rewrite it with `httpx.AsyncClient` and `asyncio.gather` (lesson 2).
