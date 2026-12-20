"""Exercise 2 · A click counter"""


class Counter:
    def __init__(self, start=0):
        self.start = start
        self.value = start

    def increment(self, by=1):
        self.value += by
        return self.value

    def reset(self):
        self.value = self.start
