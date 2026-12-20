"""Exercise 2 · Cooperative __init__

Rewrite Student so ONE super().__init__(**kwargs) call initialises all three
parents. Each parent takes its own keyword argument, passes the rest on with
super().__init__(**kwargs), and records its name in self.log so the test can
check every parent ran exactly once.

    s = Student(address="Dhaka", level=9, game="cricket")
    (s.address, s.level, s.game) -> ("Dhaka", 9, "cricket")
    s.log -> ["Family", "School", "Sports"]
"""


class Family:
    def __init__(self, address):
        self.address = address


class School:
    def __init__(self, level):
        self.level = level


class Sports:
    def __init__(self, game):
        self.game = game


class Student(Family, School, Sports):
    def __init__(self, address, level, game):
        # TODO: replace these explicit calls with one cooperative super() call
        School.__init__(self, level)
        Sports.__init__(self, game)
        Family.__init__(self, address)
