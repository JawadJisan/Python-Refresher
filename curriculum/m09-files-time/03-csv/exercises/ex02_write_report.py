"""Exercise 2 · Write a CSV report

Write `write_report(path, students)` where students is a list of dicts with
"name" and "marks" (a list of numbers). Write a CSV with the header
name,average,passed and one row per student:

    average  -> the mean rounded to 1 decimal
    passed   -> "yes" if average >= 40 else "no"

Use csv.DictWriter, newline="" and encoding="utf-8". Return the number of
rows written (excluding the header).
"""

import csv


def write_report(path, students):
    # TODO
    pass
