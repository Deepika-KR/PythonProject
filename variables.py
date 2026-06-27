import sys

x = 10
print(x)
print(type(x))

name = "Deepika"
print(name)
print(type(name))

_mobile = 6464646
id1 = 101
stud1 = "rambo"
course_fee = 25000

# Assigning same values to multiple variables
var_1 = var_2 = var_3 =10
print(var_1,var_2,var_3)

#Assigning different values to different variables
var_8,var_9,var_10 = 80,90,100
print(var_8,var_9,var_10)

# variable swabbing
a=20
b=10
a,b= b,a
print(a)
print(b)

#memory info
my_age = 30
print(type(my_age))
print("Size of my_age variable: ", sys.getsizeof(my_age))

my_name = "Deepika"
print(type(my_name))
print("Size of my_name variable: ", sys.getsizeof(my_name))

# complex data type
num = 5+3j
print(type(num))

# List Data type ( ordered + mutable + duplicates allowed)
students = ["Anil", "Deepak","Mani","Mani"]
print(students)
print(type(students))

# tuple data type ( ordered + immutable + duplicates allowed)
courses = ("Java","Python", "GenAI","Python")
print(courses)
print(type(courses))

# Set data type ( unordered + Mutable + No duplicates)
skills = {"Java","Python","GenAI","Python","Cloud"}
print(skills)
print(type(skills))

# dictionary data type (Key-value pair)
student = {
    "id" : 101,
    "name" : "Deepika",
    "course" : "GenAI"
}
print(student)
print(type(student))

# Student data
student_id = 120
student_name = "Deepika"
student_course = "GenAI"
fee = 5000.00
is_paid = True
content = ["Basics","Variables","OOPS","DSA"]

