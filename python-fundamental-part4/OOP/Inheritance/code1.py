class Employee:
    start_time = "10am"
    end_time = "6pm"

class Teacher(Employee):
    def __init__(self,subject):
        self.subject = subject

    def change_time(self,new_end_time):
        self.end_time = new_end_time

class AdminStaff(Employee):
    def __init__(self,role):
        self.role = role

t1 = Teacher("Math")
print(t1.subject,t1.start_time,t1.end_time)
t1.change_time("7pm")

staff1 = AdminStaff("Manager")
print(staff1.role,staff1.start_time,staff1.end_time)