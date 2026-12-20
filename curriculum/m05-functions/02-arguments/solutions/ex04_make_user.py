"""Exercise 4 · Build a record with defaults"""


def make_user(name, email, role="student", active=True):
    return {
        "name": name.strip().title(),
        "email": email.strip().lower(),
        "role": role,
        "active": active,
    }
