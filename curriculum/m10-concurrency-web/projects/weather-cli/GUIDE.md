# Weather CLI: step by step

Test as you go: `uv run pytest curriculum/m10-concurrency-web/projects/weather-cli`
Try the real thing: `uv run python curriculum/m10-concurrency-web/projects/weather-cli/starter/weather.py Dhaka`

### Step 1 · Look at the real data first
Open both example URLs from SPEC.md in your browser. Find each field you need in the JSON before writing any code. That habit saves hours with every API.

### Step 2 · `find_place`
```python
results = get_json(GEO_URL, {"name": city, "count": 1}).get("results") or []
if not results:
    raise LookupError(...)
```
Then build the `Place` from `results[0]`.

### Step 3 · Params as data
Build the forecast params as a dict, and add the two imperial keys with `if units == "imperial": params |= {...}`.

### Step 4 · The code table
Write the table as a dict from a tuple of codes to text, then flatten it once into `{code: text}`:
```python
CODES = {code: text for codes, text in TABLE.items() for code in codes}
```
After that, `describe` is just `CODES.get(code, "Unknown")`.

### Step 5 · Formatting
`data["current"]` holds the numbers, and `data["current_units"]` holds `"°C"` or `"°F"` and `"km/h"` or `"mp/h"`. Use an f-string with `:.1f` for the temperatures.

### Step 6 · `main` and argparse
```python
parser = argparse.ArgumentParser(description="Current weather for a city")
parser.add_argument("city", nargs="?")
parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
args = parser.parse_args(argv)        # argv=None means "use sys.argv"
```
Wrap the API calls in `try` / `except LookupError` / `except requests.RequestException`, and **return** an exit code instead of calling `sys.exit` inside `main`. The `if __name__ == "__main__":` block does `raise SystemExit(main())`.

### Why `get_json` is a parameter
The tests pass a fake `get_json` that returns canned dicts and records the URLs and params it was called with. Your code can't tell the difference, the tests run offline in milliseconds, and you can simulate failures, like an unknown city or the network going down, that are hard to trigger for real.

> In the browser playground there's no command line, so `main()` asks for the city instead. The live API works there too.
