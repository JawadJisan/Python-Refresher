"""Exercise 4 · Status label"""


def status_label(is_online, minutes_since_seen):
    return "online" if is_online else "away" if minutes_since_seen < 10 else "offline"
