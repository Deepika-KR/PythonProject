class Student:

    inst_name = "Ashok IT"

    def __init__(self,name):
        self.name = name

    def display_result(self):
        print(self.name,"-----",Student.inst_name)

    def welcome():
        print("welcome")

s1 = Student("Kanu")
s1.display_result() # s1.display_result(s1)
s2 = Student("Deepika") # s2.display_result(s2)
s2.display_result()
Student.welcome() # welcome()

