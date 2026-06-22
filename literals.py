# integer literlas
from typing import LiteralString

age = 25
student_id = 101
print(age)
print(student_id)

# float literals
price = 9.99
percentage = 15.55
print(price)
print(percentage)

# string literals
name = 'cpu'
city = "amplify"
msg = """
Welcome to python batch
with real time projects
 """
print(name)
print(city)
print(msg)

# Boolean literals
is_activated = True
print(is_activated)

is_completed = False
print(is_completed)

#None literals
result= None
print(result)

# Collection literals
# List Literal (mutable)
students = ["Deepika", "Radhi", "Karuna", "Deepika"]
print(students)

#tuple Literal (immutable)
courses = ("Python","Java","GenaI","Python")
print(courses)

# set Literal(no duplicates, no order)
cities = {"Chennai", "Pune","Hyderabad","Mumbai","Hyderabad"}
print(cities)

#Dictionary Literal (Keys should be unique, values can be duplicated). It looks similar to JSON data
student = {
    "name" : "Deepika",
    "age" : 22,
    "gender": 'female',
}
print(student)

students = [
    {
    "name" : "Karuna",
    "age" : 25,
    "gender": 'female',
    },
    {
    "name": "Karuna",
    "age" : 25,
    "gender": 'female',
    }
]
print(students)