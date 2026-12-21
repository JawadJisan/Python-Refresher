from dataclasses import dataclass

import requests

GEO = "https://geocoding-api.open-meteo.com/v1/search"


@dataclass
class Place:
    name: str
    region: str
    country: str
    lat: float
    lon: float

    @classmethod
    def from_api(cls, raw):
        return cls(
            name=raw["name"],
            region=raw.get("admin1", "?"),  # optional in the API
            country=raw.get("country", "?"),
            lat=raw["latitude"],
            lon=raw["longitude"],
        )


def search(name, count=5):
    r = requests.get(GEO, params={"name": name, "count": count}, timeout=10)
    r.raise_for_status()
    return [Place.from_api(raw) for raw in r.json().get("results", [])]


for place in search("Paris"):
    print(f"{place.name}, {place.region}, {place.country}  ({place.lat:.2f}, {place.lon:.2f})")

print(search("Qwxzzy"))  # nothing matched: the API leaves out "results" entirely
