class Student:
    def __init__(self,name,course):
        self.name = name  # Instance Variables
        self.course = course

s1 = Student(name="Kanu",course="Java")
s2 = Student(name="Deepika",course="Python")
print(s1.name)
print(s2.name)