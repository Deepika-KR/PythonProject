# Print numbers from  1 to 10
for i in range(1,11):
    print(i)

# Print numbers from  10 to 1
for i in range(10,0,-1):
    print(i)

# Print the multiplication table of any number entered by the user.
num = int(input("Enter number:"))

for i in range(1,11):
    print(num,"x",i,"=",num*i)

# Find the sum of numbers from 1 to 100.
total_sum = 0
for i in range(1,101):
    total_sum += i
print(" The sum is", total_sum)

# Print only the even numbers from 1 to 50.

for i in range(2,51,2):
    print(i)

# Print only the odd numbers from 1 to 50.
for i in range(1,51,2):
    print(i)

# Count how many even numbers are between 1 and 100.

total_count = 0
for i in range(1,101):
    if i % 2 == 0:
        total_count += 1
print(" Total Even numbers are", total_count)

# print triangle pattern
rows = 5
for i in range(1,rows + 1):
    print("*" *i)