name = input("Enter your name: ")
reversed_name = "".join(reversed(name))
if reversed_name == name:
    print("Palindrome!")
else:
    print("Not Palindrome!")