# # Sum of two numbers with type casting
# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# result =  a + b
# print("Result after type casting ", result)
#
# # List type casting
# course_name = ("Python")
# letters = list(course_name)
# print(letters)
#
# # Tuple type casting
# numbers = [10,20,30]
# result = tuple(numbers)
# print(result)
#
# # Set type casting
# numbers = [10,20,30,30,20]
# result = set(numbers)
# print(result)

# dictionary type casting
data = [("name","Deepika"),("Course","GenAI")]
result = dict(data)
print(result)

# Implicit Casting
a = 10
b = 2.5
result = a + b
print("Result", result)

# Explicit casting ( Here we manually converting datatype
i = "10"
j = "20"
result = int(i) + int(j)
print("Result", result)
print(type(result))