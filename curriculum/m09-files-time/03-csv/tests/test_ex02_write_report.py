import csv

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_write_report")


def test_report(tmp_path):
    path = tmp_path / "report.csv"
    students = [{"name": "Ada", "marks": [90, 85]}, {"name": "Bo, Jr.", "marks": [30, 41, 20]}]
    assert ex.write_report(path, students) == 2
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows == [
        {"name": "Ada", "average": "87.5", "passed": "yes"},
        {"name": "Bo, Jr.", "average": "30.3", "passed": "no"},
    ]


def test_no_blank_lines(tmp_path):
    path = tmp_path / "report.csv"
    ex.write_report(path, [{"name": "A", "marks": [50]}])
    assert "\n\n" not in path.read_text(encoding="utf-8")
