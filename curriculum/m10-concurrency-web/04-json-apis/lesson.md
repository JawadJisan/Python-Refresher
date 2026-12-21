---
title: Working with JSON APIs
summary: Real API responses are nested, paginated and sometimes missing fields. Digging safely with `.get`, shaping responses into dataclasses, walking pages with a generator, and caching with a TTL.
runtime: browser
requires: [concurrency-web/http-requests, collections/comprehensions]
---

## The idea

Getting the JSON is one line. The work is in what comes back:

```python
data = get_json(session, "https://geocoding-api.open-meteo.com/v1/search",
                {"name": "Paris", "count": 5})
for place in data.get("results", []):          # missing when nothing matched!
    print(place["name"], place.get("admin1", "?"), place["country_code"])
```

**1 · Dig defensively.** Required fields use `["key"]`, so a broken response fails loudly. Optional fields use `.get("key", default)`. For nested optional data, chain `.get` with `{}` defaults: `repo.get("license") or {}`, then `.get("name")`. (JS has `?.`; Python doesn't.)

**2 · Shape it at the edge.** Convert raw dicts into a small `@dataclass` as soon as they arrive. The rest of your code then gets attributes, type hints and one place where the parsing lives. M12 swaps the dataclass for Pydantic, which validates too.

```python
@dataclass
class Place:
    name: str
    country: str
    lat: float
    lon: float

    @classmethod
    def from_api(cls, raw):
        return cls(raw["name"], raw.get("country", "?"), raw["latitude"], raw["longitude"])
```

**3 · Pages are a generator.** APIs return results in pages (`?page=2`, or a `next` cursor). A generator hides that loop, so callers just write `for item in iter_items(...)` and can stop early without fetching extra pages.

**4 · Don't refetch what you just fetched.** A tiny cache with a time-to-live (TTL) saves calls and rate limit. Pass the clock in so tests can move time forward.

## JS → Python

| JS | Python |
|---|---|
| `data.results ?? []` | `data.get("results", [])` |
| `repo.license?.name` | `(repo.get("license") or {}).get("name")` |
| `interface Repo { ... }` + casting | `@dataclass class Repo` + `from_api` (or Pydantic) |
| `async function* pages()` | a generator with `yield` (M8) |
| `const { name, stars } = obj` | `name, stars = obj["name"], obj["stars"]` |
| `lru-cache` with `ttl` | a dict of `(value, saved_at)` + `time.monotonic()` |

## Examples

[▶ examples/places.py](examples/places.py)

## Common mistakes

- **`data["results"]` when there may be no results** gives a `KeyError`. Read the API docs for which fields are optional, then use `.get`.
- **`.get` on everything.** If a field is required, a silent `None` just moves the crash somewhere confusing. Fail early with `[]`.
- **Passing raw dicts deep into your app.** Every function has to know the API's field names. Convert once, at the edge.
- **Collecting every page into a list first** when the caller only needs the first match.
- **`(x.get("a") or {}).get("b")` vs `x.get("a", {}).get("b")`.** The second one breaks when the key exists with value `null`.
- **Using `time.time()` for TTLs.** It jumps when the system clock changes; `time.monotonic()` doesn't.

## Teach it

- Search Open-Meteo for "Paris": students are surprised by the results (there's more than one Paris). Then search for gibberish and show the missing `results` key.
- Have students write the dataclass for a real response they pick themselves.
- Show a generator stopping after page 1 when `next(...)` finds a match early.
