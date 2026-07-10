# Defining the function
def greet():
    print("Welcome to Python!")

#calling the function
greet()
greet()
greet()

# Functions with parameters
def greet(name):
    print(name,"welcome to Python!")

greet("Deepika")
greet("Karuna")

# Function will multiple parameters
def student_data(name,course):
    print("The student name is:",name)
    print("The student course is:",course)

student_data("Deepika","Python")
student_data("Karuna","Gen AI")

# Function with return value
def add(a,b):
    return a+b
result = add(3,4)
print(result)

# Function without return value
def greet():
    print("welcome to Python!")

result = greet()
print(result)

# func
def mul(a,b):
    return a*b
    print("Completed")

result = mul(10,20)
print(result)

def test():
    print("Before return")
    return
    print("After return")

test()

# Even or odd number
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
result = check_even_odd(10)
print(result)

# Function to find biggest number
def biggest_number(a,b):
    if a > b:
        return a
    else:
        return b
result = biggest_number(10,20)
print(f"The biggest is {result}")

# Positional arguments
def student(name,course):
    print("The student name is:",name)
    print("The student course is:",course)

student("Deepika","Python")

# Keyword arguments
def student(name,course):
    print("The student name is:",name)
    print("The student course is:",course)
student(course ="Gen AI", name = "Deepika")

# Default arguments
def enroll_student(name,course = "Gen AI"):
    print("Student_name:",name)
    print("Enrolled_course:",course)

enroll_student(name = "Karuna",course = "Python")
enroll_student(name = "Deepika")

# Variable length Arguments
def print_numbers(*args):
    print(args)

print_numbers(10)
print_numbers(1,2,3,4,5)
print_numbers(10,20)
print_numbers(10,20,30,40,50)

# Add 2 numbers using variable length arguments
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(10,20,30,40,50))
print(add_numbers(10,20))

# keyword variable length arguments
def student_details(**kwargs):
    print(kwargs)
student_details(name = "Deepika", course = "Gen AI")
student_details(name = "Karuna", course = "Python",fee=10000)
