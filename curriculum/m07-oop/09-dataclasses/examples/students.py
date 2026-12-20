from dataclasses import asdict, dataclass, field, replace


@dataclass
class Student:
    name: str
    level: int
    id: int = 0
    subjects: list[str] = field(default_factory=list)


alia = Student("Alia", 10, 9)
alia.subjects.append("math")
print(alia)                                         # generated __repr__
print(alia == Student("Alia", 10, 9, ["math"]))     # generated __eq__
print(asdict(alia), replace(alia, level=11))


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0
    patch: int = 0

    def __post_init__(self):
        if min(self.major, self.minor, self.patch) < 0:
            raise ValueError("version parts can't be negative")


print(sorted([Version(1, 10), Version(1, 2), Version(0, 9, 9)]))
print({Version(1): "first stable"})                 # frozen -> hashable
try:
    Version(1).major = 2
except AttributeError as err:                       # FrozenInstanceError
    print(type(err).__name__, err)
