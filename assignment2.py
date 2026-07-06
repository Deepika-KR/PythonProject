# Even or add number
num1 = int(input("Enter a number: "))

if num1 % 2 == 0:
    print(num1, "is even")
else:
    print(num1, "is odd")

#largest of two numbers
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
if a >b:
    print(a, "is largest")
else:
    print(b, "is largest")

#largest of three numbers
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))
if a >b and a > c:
    print(a, "is largest")
elif b > a and b > c:
    print(b, "is largest")
else:
    print(c, "is largest")

# Check whether a person is eligible to vote (age ≥ 18).
age = int(input("Enter your age: "))
if age >=18:
    print("Eligible to Vote")
else:
    print("Not eligible to Vote")

# simple calculator
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "*":
    print(num1 * num2)

elif operator == "/":
    print(num1 / num2)

else:
    print("Invalid operator")