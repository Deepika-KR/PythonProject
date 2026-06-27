print ("option1:Check balance")
print ("option2: Deposit")
print("option3: withdraw")
print("option4: Exit")
balance = 10000

options = int(input("Enter your option: "))
if options == 1:
      print("The current balance is",balance)
elif options == 2:
    deposit_amount = int(input("Enter your deposit amount: "))
    balance = balance + deposit_amount
    print("Updated balance is",balance)
elif options == 3:
    withdraw_amount = int(input("Enter your withdraw amount: "))
    balance = balance - withdraw_amount
    print("The Withdrawn balance is",balance)
elif options == 4:
    print("Exit the card")
else:
    print("Invalid option")