"""Exercise 2 · Auto-numbered objects

Write a class `Ticket` where every new ticket gets the next id, starting at 1,
using a CLASS attribute `next_id`. Each ticket stores `id` and `title`.

    Ticket.next_id = 1    (the class attribute)
    a = Ticket("bug"); b = Ticket("feature")
    a.id -> 1, b.id -> 2, Ticket.next_id -> 3

Careful: `self.next_id += 1` would NOT update the class attribute.
"""


class Ticket:
    pass  # TODO
