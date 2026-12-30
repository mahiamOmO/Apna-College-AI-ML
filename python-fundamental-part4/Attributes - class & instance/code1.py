class Student:
    college_name = "Apna College"  #class attributes
   
    def __init__(self,name,gpa):
        self.name = name
        self.gpa = gpa
    
stu1 = Student("Rahul",3.8)

print(stu1.name)
print(stu1.gpa)
print(Student.college_name)