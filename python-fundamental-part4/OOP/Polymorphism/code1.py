class Employee:
    def get_designation(self):
        print("designation = Employee")


class Teacher(Employee):
    def get_designation(self):
        print("designation = Teacher")


class Accountant(Employee):
    def get_designation(self):
        print("designation = Accountant")


t1 = Teacher()
t1.get_designation()

acc1 = Accountant()
acc1.get_designation()
