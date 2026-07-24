class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def display_result(self):
        if self.marks > 35: # Instance methods
            print(self.name, "Passed")
        else:
            print(self.name, "Failed")
s1 = Student("James",20)
s1.display_result()
s2 = Student("Deepika",90)
s2.display_result()

# Class variables
