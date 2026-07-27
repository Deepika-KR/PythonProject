a = int(input("Enter first number"))
b = int(input("Enter second number"))

result = a/b
print(result)

# Value error
num = int(input("Enter value : "))
print(num)

# Type error
result = "10" + 20
print(result)

## IndexError
numbers = [10, 20, 30]
print(numbers[5])

## KeyError
student = {
    "name" : "Ashok",
    "course" : "GEN AI"
}
print(student["age"])

## FileNotFoundError
file = open("students.txt", "r")
print(file.read())

## NameError
print(course)

## AttributeError
numbers = [10, 20, 30]
numbers.upper()

## ImportError
from math import addition