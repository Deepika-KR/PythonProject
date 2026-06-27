# Arithmetic operators
a = 10
b = 20

result = a + b # Addition operator
print(result)

result = a - b
print(result)

result = a * b
print(result)

result = a / b
print(result)

# It returns remainder
result = a % b
print(result)

# floor division operation ( Return Quotient without decimal value)
result = a // b
print(result)

# Additional assignment
balance = 1000
deposit_amount = 500
#balance = balance + deposit_amount
balance += deposit_amount
print("Final balance:", balance)

withdrawal_amount = 200
balance -= withdrawal_amount
print("Final balance:", balance)

uname = "admin"
pwd = "money@123"
print(uname == "admin" and pwd == "money@123")
print(uname != "" or pwd != "")

is_logged_in = True
print(not is_logged_in)

# Membership operators are used to check whether a value is available inside a sequence like list, tuple, string, etc
students = ["Deepika","Sweta", "Mirci"]
print("Deepika" in students)
print("sweta" in students)
print("Mirci" in students)

print("Kenny" not in students)

##** Assignment operators are used to assign values to variables.

x = 10
print(x)   # 10

x += 5     # x = x + 5
print(x)   # 15

x -= 3     # x = x - 3
print(x)   # 12

x *= 2     # x = x * 2
print(x)   # 24

x /= 4     # x = x / 4
print(x)   # 6.0

x //= 2    # x = x // 2
print(x)   # 3.0

x %= 2     # x = x % 2
print(x)   # 1.0

# Logical operators
age = 25
salary = 50000

print(age > 18 and salary > 30000)
# True because both conditions are True

print(age > 18 or salary > 80000)
# True because one condition is True

print(not age > 18)
# False because age > 18 is True, not True becomes False

# Identity operators are used to compare memory location of objects
a = 10
b = 10

print(a is b)      # True
print(a is not b)  # False
