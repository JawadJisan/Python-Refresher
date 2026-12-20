"""Exercise 3 · Totals per category from CSV text"""

import csv
import io


def totals(text):
    result = {}
    for row in csv.DictReader(io.StringIO(text)):
        result[row["category"]] = result.get(row["category"], 0) + float(row["amount"])
    return {category: round(total, 2) for category, total in result.items()}
