"""Exercise 1 · Extend a parent class"""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_pay(self):
        return self.salary * 12


class Manager(Employee):
    def __init__(self, name, salary, reports=None):
        super().__init__(name, salary)
        self.reports = reports if reports is not None else []

    def annual_pay(self):
        return super().annual_pay() * 1.1

    def add_report(self, employee):
        self.reports.append(employee)
