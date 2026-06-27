age = 20

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not eligible to Vote")

# Student marks
marks = int(input("Enter marks:"))

if marks >= 90:
    print("A Grade")
elif marks >=75:
    print("B Grade")
elif marks >=65:
    print("C Grade")
elif marks >=35:
    print("Just pass")
else:
    print("Student Failed")

# Withdraw balance
balance = 5000
withdraw_amount = int(input("Enter amount to withdraw:"))

if balance > 0:
    if withdraw_amount <= balance:
        balance = balance - withdraw_amount
        print("Withdrew Successful")
        print("Remaining balance:", balance)
    else:
        print("Insufficient Balance")
else:
    print("Funds not available")

###### match case(When we want to check multiple conditions  ########
print("1. Add Student")
print("2. View Student")
print("3. Update Student")
print("4. Delete Student")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Student add operation selected")
    case 2:
        print("Student View Operation selected")
    case 3:
        print("Student Update Operation selected")
    case 4:
        print("Student Delete Operation selected")
    case _:
        print("Invalid Choice")
