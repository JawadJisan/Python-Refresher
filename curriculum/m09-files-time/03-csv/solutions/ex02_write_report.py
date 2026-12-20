"""Exercise 2 · Write a CSV report"""

import csv


def write_report(path, students):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "average", "passed"])
        writer.writeheader()
        for student in students:
            average = round(sum(student["marks"]) / len(student["marks"]), 1)
            writer.writerow(
                {
                    "name": student["name"],
                    "average": average,
                    "passed": "yes" if average >= 40 else "no",
                }
            )
    return len(students)
