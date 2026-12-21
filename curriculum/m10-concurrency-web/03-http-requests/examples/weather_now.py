import requests

BASE = "https://api.open-meteo.com/v1/forecast"
cities = {"Dhaka": (23.71, 90.41), "London": (51.51, -0.13), "Tokyo": (35.68, 139.69)}

with requests.Session() as session:  # reuses the connection for all three calls
    for city, (lat, lon) in cities.items():
        r = session.get(
            BASE,
            params={"latitude": lat, "longitude": lon, "current": "temperature_2m,wind_speed_10m"},
            timeout=10,
        )
        r.raise_for_status()
        now = r.json()["current"]
        print(f"{city:<7} {now['temperature_2m']:>5}°C  wind {now['wind_speed_10m']} km/h")

print(r.url)  # see how params= built the query string

bad = requests.get(BASE, params={"latitude": 999}, timeout=10)
print(bad.status_code, bad.ok)  # 400 False, and nothing was raised yet
try:
    bad.raise_for_status()
except requests.HTTPError as err:
    print("HTTPError:", err.response.status_code, err.response.json().get("reason"))
