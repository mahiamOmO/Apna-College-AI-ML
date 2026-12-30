class Student:
    college_name = "Apna College"  #class attributes
    PI = 3.14  #class attributes
   
    def __init__(self,name,gpa):
        self.name = name
        self.gpa = gpa
        self.PI = 3.14  #instance attributes
    
stu1 = Student("Rahul",3.8)

print(stu1.name)
print(stu1.gpa)
print(Student.PI)