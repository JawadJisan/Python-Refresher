"""Exercise 1 · Average a column"""

import csv


def column_average(path, column):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if column not in (reader.fieldnames or []):
            raise KeyError(column)
        values = [float(row[column]) for row in reader if row[column].strip()]
    return round(sum(values) / len(values), 2)
