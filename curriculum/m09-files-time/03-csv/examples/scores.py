import csv
import io
from pathlib import Path

path = Path("scores.csv")
rows = [
    {"name": "Ada, Countess of Lovelace", "score": 95},
    {"name": "Bo", "score": 9},
    {"name": 'Cy "the coder"', "score": 10},
]

with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(rows)

print(path.read_text(encoding="utf-8"))            # see the automatic quoting

with open(path, newline="", encoding="utf-8") as f:
    records = list(csv.DictReader(f))

print([r["score"] for r in sorted(records, key=lambda r: r["score"])])        # strings!
print([r["name"] for r in sorted(records, key=lambda r: int(r["score"]), reverse=True)])

text = "city;temp\nDhaka;31\nOslo;-2\n"                                         # CSV from a string
print([(r["city"], int(r["temp"])) for r in csv.DictReader(io.StringIO(text), delimiter=";")])
path.unlink()
