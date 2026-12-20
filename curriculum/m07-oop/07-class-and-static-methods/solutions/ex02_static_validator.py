"""Exercise 2 · A static helper"""

import re


class User:
    def __init__(self, username):
        if not self.is_valid_username(username):
            raise ValueError(f"invalid username: {username!r}")
        self.username = username

    @staticmethod
    def is_valid_username(name):
        return re.fullmatch(r"[A-Za-z]\w{2,15}", name, re.ASCII) is not None
