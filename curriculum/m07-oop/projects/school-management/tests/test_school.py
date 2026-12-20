import dataclasses

import pytest

from pyrefresh_testing import load_exercise

sm = load_exercise(__file__, "school")

REPORT = (
    "Welcome to Phitron\n"
    "------- Teachers -------\n"
    "Teacher #101: Tom Cruise (Data Structure)\n"
    "------- Students -------\n"
    "Student #1: Pritha (class 9)\n"
    "Student #2: Jobayer (class 10)"
)


def build():
    school = sm.School("Phitron")
    school.enroll("Pritha", 8000, 9)
    school.enroll("Jobayer", 9000, 10)
    school.hire("Tom Cruise", "Data Structure")
    return school


def test_people_are_dataclasses():
    alia = sm.Student("Alia", 1, 10)
    assert dataclasses.is_dataclass(alia)
    assert isinstance(alia, sm.Person)
    assert alia == sm.Student("Alia", 1, 10)
    assert alia.describe() == "Student #1: Alia (class 10)"
    assert sm.Teacher("Tom", 101, "Python").describe() == "Teacher #101: Tom (Python)"


def test_enroll_and_ids():
    school = sm.School("X")
    first = school.enroll("A", 6500, 1)
    with pytest.raises(sm.EnrollmentError, match="B paid 100, but the fee is 6500"):
        school.enroll("B", 100, 1)
    second = school.enroll("C", 7000, 2)
    assert (first.id, second.id) == (1, 2)
    assert len(school) == 2


def test_error_is_an_exception():
    assert issubclass(sm.EnrollmentError, Exception)


def test_fee_is_shared_lists_are_not():
    assert sm.School.FEE == 6500
    a, b = sm.School("a"), sm.School("b")
    a.enroll("x", 7000, 1)
    assert b.students == []
    assert sm.School.change(8000) == 1500


def test_hire_and_find():
    school = build()
    assert school.find(101).name == "Tom Cruise"
    assert school.find(2).name == "Jobayer"
    with pytest.raises(KeyError):
        school.find(999)


def test_str_report_without_printing(capsys):
    assert str(build()) == REPORT
    assert capsys.readouterr().out == ""


def test_empty_sections():
    assert str(sm.School("New")) == (
        "Welcome to New\n------- Teachers -------\n(none)\n------- Students -------\n(none)"
    )


def test_repr():
    assert repr(build()) == "School('Phitron', 2 students, 1 teachers)"


def test_main(capsys):
    sm.main()
    out = capsys.readouterr().out
    assert out == "Error: Partha paid 5000, but the fee is 6500\n" + REPORT + "\n"
