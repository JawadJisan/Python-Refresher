class Student:
    def __init__(self, name, currentClass, id) -> None:
        self.name = name
        self.currentClass = currentClass
        self.id = id
    def __repr__(self) -> str:
        return f'Student with name: {self.name}, class: {self.currentClass}, id: {self.id}'


alia = Student("Alia",10,9)
print(alia)

class Teacher:
    def __init__(self, name, subject, id) -> None:
        self.name = name
        self.subject = subject
        self.id = id
    def __repr__(self) -> str:
        return f'Teacher {self.name}, subject {self.subject}'

jhanker = Teacher("Jhanker","Python",100)
print(jhanker)


class School:
    def __init__(self,name) -> None:
        self.name = name
        self.teachers = []
        self.students = []
    
    def addTeacher(self,name,subject):
        id = len(self.teachers) + 101
        teacher = Teacher(name,subject,id)
        self.teachers.append(teacher)

    def enroll(self,name,fee,currentClass):
        if fee < 6500:
            return "not enough fee"
        else:
            id = len(self.students) + 1
            student = Student(name,currentClass,id)
            self.students.append(student)
            return f'{name} is enrolled with id {id} in {currentClass} this class and have this money {fee - 6500}'

    def __repr__(self) -> str:
        print(f'welcome to: {self.name}')
        print("-------Our Teachers-------")
        for teacher in self.teachers:
            print(teacher)
        print("-------Our Students-------")
        for student in self.students:
            print(student)
        return "All Done for now"
        

phitron = School("Phitron")
phitron.enroll("Partha",5000,5)
phitron.enroll("Pritha",8000,9)
phitron.enroll("Jobayer",9000,10)
phitron.addTeacher("Tom Cruse","Data Structure")

print(phitron)