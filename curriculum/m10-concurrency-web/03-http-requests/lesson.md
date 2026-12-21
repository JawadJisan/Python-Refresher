---
title: HTTP requests
summary: "`requests` for GET and POST: query params, JSON bodies, headers, **timeouts**, `raise_for_status`, sessions and retries. Plus how to test HTTP code without the network."
runtime: browser
requires: [files-time/json, advanced/exceptions]
---

## The idea

`requests` is Python's `fetch`, but synchronous and friendlier:

```python
import requests

r = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={"latitude": 23.8, "longitude": 90.4, "current": "temperature_2m"},  # ?query=string
    timeout=10,                         # seconds. ALWAYS set one; the default is "wait forever"
)
r.raise_for_status()                    # 4xx/5xx -> requests.HTTPError (fetch never throws on these!)
data = r.json()                         # parsed body -> dict

r = requests.post(
    "https://api.example.com/todos",
    json={"title": "learn requests"},   # json= serializes and sets Content-Type for you
    headers={"Authorization": f"Bearer {token}"},
    timeout=10,
)
r.status_code, r.headers["content-type"], r.text
```

- **`params=`** builds and encodes the query string. **`json=`** sends a JSON body. `data=` sends a form, which is rarely what an API wants.
- **Errors come in two kinds.** `requests.ConnectionError` and `requests.Timeout` mean you never got a response. `HTTPError` (from `raise_for_status`) means you got an error status. All of them are `requests.RequestException`.
- **`requests.Session()`** reuses connections and shared headers across calls: `s.headers["Authorization"] = ...`, then `s.get(...)`. Use one for any client that makes many calls.
- **Retry only what's worth retrying:** connection errors, `429` and `5xx`, with growing waits (exponential backoff). Never retry a `400`; it will fail the same way again.
- `httpx` has nearly the same API and adds async (`httpx.AsyncClient`). FastAPI's test client and most LLM SDKs use it.

**Make HTTP code testable** by passing the session (or a `get_json` function) in as a parameter. Tests then hand it a fake, so they run without the network, the same trick as `rng` and `clock` in earlier projects.

> In the browser playground, `requests` goes through the browser's `fetch`, so the API must allow cross-origin calls (CORS) and you can't set a `User-Agent`. Open-Meteo works. GitHub's API refuses requests without a User-Agent, so run that one locally.

## JS → Python

| JS | Python |
|---|---|
| `await fetch(url)` | `requests.get(url, timeout=10)` |
| `` `${url}?${new URLSearchParams(q)}` `` | `requests.get(url, params=q)` |
| `fetch(url, {method: "POST", body: JSON.stringify(b), headers: {"Content-Type": ...}})` | `requests.post(url, json=b)` |
| `if (!res.ok) throw ...` | `r.raise_for_status()` |
| `await res.json()` | `r.json()` |
| `res.status` | `r.status_code` |
| `AbortSignal.timeout(10000)` | `timeout=10` |
| `axios.create({baseURL, headers})` | `requests.Session()` |

## Examples

[▶ examples/weather_now.py](examples/weather_now.py)

## Common mistakes

- **No `timeout=`.** One stuck server hangs your script forever.
- **Not checking the status.** `requests` doesn't raise on a 404 or 500 (neither does `fetch`). Call `raise_for_status()`.
- **`data=` instead of `json=`** sends form-encoded text, and the API answers `415` or `422`.
- **Building query strings by hand** (`url + "?q=" + city`) breaks on spaces and `&`. Use `params=`.
- **Retrying everything,** including `400` and `401`, just makes the same error slower.
- **Calling `requests.get` inside `async def`** blocks the event loop. Use `httpx.AsyncClient` there.
- **Hard-coding the API key in the URL or code.** That's the next lesson.

## Teach it

- Fetch the live weather with Open-Meteo in the playground, then change the city's coordinates.
- Request a URL that returns 404 and show that nothing is raised until `raise_for_status()`.
- Show the fake session in the tests: "we test *our* code, not the internet."
