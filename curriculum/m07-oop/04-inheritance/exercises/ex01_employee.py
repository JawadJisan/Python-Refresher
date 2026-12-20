"""Exercise 1 · Extend a parent class

`Employee` is given. Write `Manager(Employee)` that:

* takes name, salary and a list of `reports` (default: a new empty list)
* calls super().__init__ for name and salary
* overrides `annual_pay()` to add a 10% bonus to the parent's result
* adds `add_report(employee)`

    m = Manager("Ada", 5000); m.annual_pay() -> 66000.0
"""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_pay(self):
        return self.salary * 12


class Manager(Employee):
    pass  # TODO
