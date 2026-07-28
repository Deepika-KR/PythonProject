# Else block
try:
    num1 = int(input("Enter first Number:"))
    num2 = int(input("Enter first Number:"))
    result = num1 / num2
except ZeroDivisionError as ze:
    print("Cannot divide by zero : ", ze)
else:
    print("Result : ", result)

# Finally
try:
    print(10/2)
except ZeroDivisionError as ze:
    print("Cannot divide by zero : ", ze)
finally:
    print("Program Execution Completed")

# raise keyword
age = int(input("Enter your age : "))
if age >= 18:
    print("You are old enough to vote")
else:
    raise Exception("Age must be 18 or above to vote")

## Custom Exception
try:
    age = int(input("Enter your age : "))
    if age < 18:
        raise InvalidAgeError("You are not old enough to vote")
    print("You are old enough to vote")
except InvalidAgeError as e:
    print("Invalid Age Error : ", e)
except ValueError as ve:
    print("Invalid Input: ", ve)
finally:
    print("Program Execution Completed")