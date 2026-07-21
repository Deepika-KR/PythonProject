class Student:
    id = 100
    name = "Deepika"
    def display(self):
        print(self.name)
        print(self.id)

    def study(self):
        print(self.name,"Student is studying")

s1 = Student()
s1.display()
s1.study()

