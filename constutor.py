
class Student:
    def __init__(self):
        print("Constructor called")

s1 = Student() ## Student(s1)

# Constructor with parameters
class Student:
    def __init__(self,name,course):
        self.name = name
        self.course = course

    def display(self):
        print(self.name,"--------",self.course)

s1 = Student(name="Deepika",course="Gen AI")
s1.display()
s2 = Student(name="Karuna",course="Python")
s2.display()
s3 = Student(name="Kanu",course="Java")
s3.display()