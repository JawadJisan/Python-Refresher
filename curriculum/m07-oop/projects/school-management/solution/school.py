"""School management: reference solution."""

from dataclasses import dataclass


@dataclass
class Person:
    name: str
    id: int


@dataclass
class Student(Person):
    level: int

    def describe(self):
        return f"Student #{self.id}: {self.name} (class {self.level})"


@dataclass
class Teacher(Person):
    subject: str

    def describe(self):
        return f"Teacher #{self.id}: {self.name} ({self.subject})"


class EnrollmentError(Exception):
    """Raised when a student can't be enrolled."""


class School:
    FEE = 6500

    def __init__(self, name):
        self.name = name
        self.students = []
        self.teachers = []

    def enroll(self, name, fee, level):
        if fee < School.FEE:
            raise EnrollmentError(f"{name} paid {fee}, but the fee is {School.FEE}")
        student = Student(name, len(self.students) + 1, level)
        self.students.append(student)
        return student

    @staticmethod
    def change(fee):
        return fee - School.FEE

    def hire(self, name, subject):
        teacher = Teacher(name, len(self.teachers) + 101, subject)
        self.teachers.append(teacher)
        return teacher

    def find(self, person_id):
        for person in self.students + self.teachers:
            if person.id == person_id:
                return person
        raise KeyError(person_id)

    def __len__(self):
        return len(self.students)

    def __str__(self):
        lines = [f"Welcome to {self.name}"]
        for title, people in (("Teachers", self.teachers), ("Students", self.students)):
            lines.append(f"------- {title} -------")
            lines.extend(p.describe() for p in people)
            if not people:
                lines.append("(none)")
        return "\n".join(lines)

    def __repr__(self):
        return (
            f"School({self.name!r}, {len(self.students)} students, {len(self.teachers)} teachers)"
        )


def main():
    phitron = School("Phitron")
    for name, fee, level in [("Partha", 5000, 5), ("Pritha", 8000, 9), ("Jobayer", 9000, 10)]:
        try:
            phitron.enroll(name, fee, level)
        except EnrollmentError as err:
            print(f"Error: {err}")
    phitron.hire("Tom Cruise", "Data Structure")
    print(phitron)


if __name__ == "__main__":
    main()
