"""Exercise 1 · Average a column

Write `column_average(path, column)` that reads a CSV file with a header row
and returns the average of `column` as a float rounded to 2 decimals.
Skip rows where the value is empty. Raise KeyError if the column doesn't exist.

    name,score
    Ada,95
    Bo,
    Cy,80        -> column_average(p, "score") -> 87.5
"""

import csv


def column_average(path, column):
    # TODO: open with newline="" and encoding="utf-8", use csv.DictReader
    pass
