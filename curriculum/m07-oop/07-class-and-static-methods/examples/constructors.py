from datetime import date


class User:
    count = 0

    def __init__(self, name, email):
        self.name = name
        self.email = email
        User.count += 1

    @classmethod
    def from_csv(cls, line):
        name, email = (part.strip() for part in line.split(","))
        return cls(name, email)

    @staticmethod
    def is_valid_email(text):
        return "@" in text and "." in text.split("@")[-1]

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, {self.email!r})"


class Admin(User):
    pass


print(User.from_csv("Ada, ada@x.io"))
print(Admin.from_csv("Bo, bo@x.io"))          # cls -> Admin
print(User.is_valid_email("nope"), User.count)
print(date.fromisoformat("2026-12-20"), dict.fromkeys("ab", 0))   # stdlib does the same
