class Student:

    institute_name = "Ashok IT"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance method
    def display_result(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)

        if Student.is_pass(self.marks):
            print("Result: Pass")
        else:
            print("Result: Fail")

    # Static method
    @staticmethod
    def is_pass(marks):
        return marks >= 35


s1 = Student("Ravi", 80)
s2 = Student("Kiran", 25)

s1.display_result()
print("----------------")
s2.display_result()
