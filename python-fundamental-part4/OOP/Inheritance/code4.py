class Teacher:
    def __init__(self, salary):
        self.salary = salary


class Student:
    def __init__(self, gpa):
        self.gpa = gpa


class TA(Teacher, Student):
    def __init__(self, salary, gpa, name):
        Teacher.__init__(self, salary)
        Student.__init__(self, gpa)
        self.name = name


ta1 = TA(15_000, 3.5, "John")

print(ta1.salary, ta1.gpa, ta1.name)
