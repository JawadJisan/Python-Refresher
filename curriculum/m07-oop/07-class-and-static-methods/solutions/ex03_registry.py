"""Exercise 3 · Class-wide state with a classmethod"""


class Session:
    open_count = 0

    def __init__(self, user):
        self.user = user
        self.closed = False
        Session.open_count += 1

    def close(self):
        if not self.closed:
            self.closed = True
            Session.open_count -= 1

    @classmethod
    def active(cls):
        return cls.open_count
