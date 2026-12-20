"""Exercise 3 · Class-wide state with a classmethod

Write `Session` that tracks how many sessions are open, on the class:

    Session.open_count          class attribute, starts at 0
    Session(user)               increments open_count
    close()                     decrements it (only once per session)
    @classmethod active(cls)    returns cls.open_count

    a = Session("ada"); b = Session("bo"); a.close(); a.close()
    Session.active() -> 1
"""


class Session:
    pass  # TODO
