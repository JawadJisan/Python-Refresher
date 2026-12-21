---
title: CSV files
summary: Spreadsheets as code. `csv.reader`/`writer`, `DictReader`/`DictWriter`, `newline=""`, quoting commas inside fields, and converting the strings you read into numbers.
runtime: browser
originals: [basics__file.py]
requires: [files-time/text-files, collections/dictionaries]
---

## The idea

CSV looks simple (split on commas!) until a field contains a comma, a quote or a newline. The `csv` module handles all of that:

```python
import csv

with open("scores.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):          # each row is a dict keyed by the header
        print(row["name"], int(row["score"]))

with open("out.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerow({"name": "Ada, Countess", "score": 95})   # quoted automatically
```

- **Open CSV files with `newline=""`.** Otherwise Windows writes blank lines between rows.
- `csv.reader` gives lists and `csv.DictReader` gives dicts. Prefer the dicts; the code reads better.
- **Every value comes back as a string.** Convert it: `int(row["score"])`, `float(...)`, `row["active"] == "true"`.
- Other separators: `csv.reader(f, delimiter=";")` or `"\t"` for TSV.
- To read CSV from a string (e.g. an API response), wrap it: `csv.DictReader(io.StringIO(text))`.
- For heavy data work, pandas (`pd.read_csv`) is the next step. The `csv` module is perfect for scripts and small apps.

## JS → Python

| JS | Python |
|---|---|
| `text.split("\n").map(l => l.split(","))` (breaks on quoted commas) | `csv.reader(f)` |
| `papaparse` with `header: true` | `csv.DictReader(f)` |
| `Papa.unparse(rows)` | `csv.DictWriter(f, fieldnames).writerows(rows)` |
| `Number(row.score)` | `int(row["score"])` / `float(...)` |

## Examples

[▶ examples/scores.py](examples/scores.py)

## Common mistakes

- **`line.split(",")`** breaks on `"Dhaka, Bangladesh"`. Use the csv module.
- **Forgetting `newline=""`** gives an empty line after every row on Windows.
- **Doing maths on strings.** `"9" > "10"` is True, because strings compare character by character.
- **A `DictWriter` row with keys missing from `fieldnames`** raises `ValueError: dict contains fields not in fieldnames`.

## Teach it

- Put a name with a comma in a CSV, parse it with `split(",")` (broken), then with `csv.reader` (correct).
- Open the generated file in Excel or Google Sheets. Students love seeing their Python output as a spreadsheet.
- Sort by a numeric column without converting it first, and watch "9" beat "10". Then fix it with `key=lambda r: int(r["score"])`.
