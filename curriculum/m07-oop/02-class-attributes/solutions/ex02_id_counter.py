"""Exercise 2 · Auto-numbered objects"""


class Ticket:
    next_id = 1

    def __init__(self, title):
        self.title = title
        self.id = Ticket.next_id
        Ticket.next_id += 1
