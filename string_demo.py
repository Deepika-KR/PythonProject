name = "Python"
print(name[0])
print(name[-1])

# Slicing operations
print(name[0:3])
print(name[3:])
print(name[:3])
print(name[:])

#name[0] = "J" # Error cannot be modified
#print(name)

fname = "Deepika"
lname = "Karuna"
print(fname+" "+lname)
print(lname*3)
print(len(fname))

# check character or word exists ( True /False )
course = "Gen AI and Agentic AI"
print("AI" in course)
print("Python" in course)

# string with for loop
for letter in course:
    print(letter)

# String methods
# upper() : convert all characters to upper case
# lower() : convert all characters to lower case
# title() : First character of every word converts into upper case
# capitalize() : converts first letter of string into uppercase.
# strip() : removes spaces from beginning and ending of string.
# lsstrip() : lstrip() removes spaces from left side.
# rsstrip() : rstrip() removes spaces from right side.
# replace() : Replace old value with new value and creates new string
# split() : splits string into list of elements
# join() : joins list values into string (we can give delim)
# find() : returns index position of given value.
# count() : returns how many times value is repeated
# startsWith() : checks whether string starts with given value.
# endsWith() : checks whether string ends with given value.
# isdigit() : checks whether all characters are digits.
# isalpha() : checks whether all characters are alphabets.
# isalnum() : checks whether all characters are alphabets or numbers.
# format() : Construct a string with dynamic values

str_msg = (" Welcome to Gen AI ")
print(str_msg)
str_msg.upper()
print(str_msg.upper())
str_msg.lower()
print(str_msg.lower())
str_msg.strip()
print(str_msg.strip())
str_msg.lstrip()
print(str_msg.lstrip())
str_msg.rstrip()
print(str_msg.rstrip())
str_msg.split()
print(str_msg.split())

msg = " I like Python"
new_msg = msg.replace("Python", "Gen AI")
print(new_msg)

courses = ["Python","Java","Ruby","C++"]
result = ",".join(courses)
print(result)

msg = "i like Gen AI"
print(msg.title())
print(msg.capitalize())

str1 = "welcome to Python"
print(str1.find('c'))
print(str1.find('z'))

print(str1.index('c'))
#print(str1.index('z')) # Error occurs

print(str1.count('t'))
print(str1.startswith('t'))
print(str1.endswith('n'))

mobile = "90334355"
print(mobile.isdigit())

name = "Deepika"
print(name.isalnum())

pwd = "Money@123"
print(pwd.isalnum())

# String formatting is used to insert variable values into a string
name = "Deepika"
course = "Gen AI"
print("Student name is",name, "and course is", course)
print("Student name is" + name + " and course is " + course)

msg = "Student name is {} and course is {}".format(name,course)
print(msg)

msg = f"Student name is {name} and course is {course}"
print(msg)

email = input("Enter input email:")

# Validate email contains @ and . or not

if "@" in email and "." in email:
    print("Email is valid")
else:
    print("Email is not valid")

# count words in a sentence
sentence = "Python is easy to learn"
words = sentence.split()
print(words)
print("words count:",len(words))

# Generate username based on name and phno

name = "Deepika"
ph_no = "4325235325"

user_name = name.lower()+ph_no[-4:]
print(user_name)
