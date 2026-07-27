a = int(input("Enter First Number : "))
b = int(input("Enter Second Number : "))

try:
    result = a / b
    print("Result:", result)

except:
    print("Invalid Number Entered")

# example 2
try:
    a = int(input("Enter first Number:"))
    b = int(input("Enter second Number:"))
    result = a / b
    print("Result : ", result)
except ValueError as ve:
    print("Please enter only numbers : ", ve)
except ZeroDivisionError as ze:
    print("Don't enter zeros : ", ze)
except Exception as e:
    print("Some Problem Occured : ", e)
print("Program Execution Completed")