"""Exercise 2 · Cooperative __init__"""


class Family:
    def __init__(self, address, **kwargs):
        self.log = getattr(self, "log", []) + ["Family"]
        self.address = address
        super().__init__(**kwargs)


class School:
    def __init__(self, level, **kwargs):
        self.log = getattr(self, "log", []) + ["School"]
        self.level = level
        super().__init__(**kwargs)


class Sports:
    def __init__(self, game, **kwargs):
        self.log = getattr(self, "log", []) + ["Sports"]
        self.game = game
        super().__init__(**kwargs)


class Student(Family, School, Sports):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
