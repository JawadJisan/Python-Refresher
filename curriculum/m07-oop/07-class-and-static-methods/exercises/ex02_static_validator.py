"""Exercise 2 · A static helper

Write `User(username)` whose __init__ raises ValueError unless
User.is_valid_username(username) is True.

    @staticmethod is_valid_username(name)
        3-16 characters, letters/digits/underscore only, must start with a letter

    User.is_valid_username("ada_99") -> True   (callable on the class, no object needed)
    User("9lives") -> ValueError
"""


class User:
    pass  # TODO
