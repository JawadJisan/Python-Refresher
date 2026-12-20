class A:
    def __init__(self):
        print("A init")


class B(A):
    def __init__(self):
        print("B init")
        super().__init__()


class C(A):
    def __init__(self):
        print("C init")
        super().__init__()


class D(B, C):                        # the diamond
    def __init__(self):
        print("D init")
        super().__init__()


D()                                   # D, B, C, A: each once
print([cls.__name__ for cls in D.__mro__])


class ReprMixin:
    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({fields})"


class Student(ReprMixin):
    def __init__(self, name, level):
        self.name = name
        self.level = level


print(Student("Alia", 10))
