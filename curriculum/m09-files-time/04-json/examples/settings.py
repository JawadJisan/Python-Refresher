import json
from datetime import date
from pathlib import Path

raw = '{"user": "ada", "theme": "dark", "volume": 7, "beta": false, "last_file": null}'
settings = json.loads(raw)
print(type(settings), settings)                     # a plain dict; false -> False, null -> None

settings["volume"] += 1
settings["recent"] = ("a.py", "b.py")               # a tuple is written as a JSON array
print(json.dumps(settings, indent=2, sort_keys=True))

path = Path("settings.json")
with open(path, "w", encoding="utf-8") as f:        # dump/load = files
    json.dump(settings, f, indent=2, ensure_ascii=False)
print(json.loads(path.read_text(encoding="utf-8"))["recent"])   # came back as a list
path.unlink()

print(json.loads(json.dumps({1: "one"})))           # int keys come back as strings

try:
    json.dumps({"today": date(2026, 12, 21)})
except TypeError as err:
    print("TypeError:", err)
print(json.dumps({"today": date(2026, 12, 21).isoformat()}))

try:
    json.loads("{'a': True}")                       # Python repr, not JSON
except json.JSONDecodeError as err:
    print("JSONDecodeError:", err)
