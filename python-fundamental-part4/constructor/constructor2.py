class Student:

    def __init__(self, name, cgpa):  #parameterized constructor
        self.name = name
        self.cgpa = cgpa

    #def __init__(self):
        #print("obj is being consructed..")    #there will be one constructor only one init method otherwise it will give error

    def get_cgpa(self):  #stu1
        return self.cgpa

stu1 = Student("Mahia", 3.8)
stu2 = Student("Fahia", 3.8)
stu13 = Student("Maria", 3.8)

print(stu1.get_cgpa())
print(f"{stu1.name} has cgpa = {stu1.get_cgpa()}")