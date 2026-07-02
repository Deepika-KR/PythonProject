from statistics import covariance

numbers = ()
print(numbers)

courses = ("Java", "Python", "PHP","DEVOPS","Gen AI")
print(courses)
print(type(courses))
print(courses[1])
print(courses[-1])
print(courses[1:3])
print(courses[:2])
print(courses[2:])
print(courses[::2])
print(courses.index("Python"))

# Tuple packing
student = "Deepika" , "Female", 5757575
print(student)

# Tuple unpacking
student = ("Deepika" , "Female", 5757575)
name,gender,age = student
print(name)
print(gender)
print(age)

# len()
# max()
# min()
# sum()
# sorted

numbers = (10,20,30,40,35)
print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
sorted_numbers = sorted(numbers) # Sorted will return a sorted value. It returns new list
print(sorted_numbers)

sorted_numbers = sorted(numbers, reverse=True) # It returns new list in decending order
print(sorted_numbers)

courses = ("Java", "Python", "PHP","DEVOPS","Gen AI")

# convert tuple to list
course_list = list(courses)
course_list[0] = "MERN"
print(course_list)

# check value exists in tuple
if "Python" in course_list:
    print("Python course is available")
else:
    print("Python course is not available")

# In tuple  concatenation, so creates new tuple
frontend = ("HTML","CSS")
backend = ("Python","Django")
full_stack = frontend + backend
print(full_stack)
print(type(full_stack))

convert_list=list(full_stack)
convert_list.insert(10,"Python")
print(len(convert_list))
print(convert_list[4])
print(convert_list)

