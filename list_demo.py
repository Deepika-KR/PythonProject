# List creation
courses = ["Java","Python","Devops","GenAI"]

# Access list elements
print(courses[0])
print(courses[1])
print(courses[2])

# positive indexing (Starts from left to right)
items = ["Laptop","mouse","Keyboard","Monitor"]
print(items[0])

# Negative indexing (Starts from right to left)
print(items[-1])

# List slicing :: used to get part of list
# syntax : List_name[Start:end]
numbers = [10,20,30,40,50,60]
print(numbers) # print all elements available in the list
print(numbers[1:4]) # start index inclusive, end index exclusive
print(numbers[:-3]) # print from 0th index to 2nd index
print(numbers[2:]) # print from 2nd index to last index
print(numbers[::2]) # Step by 2
print(numbers[::-1]) # print in reverse order

################
#List operations
################

# append : append() adds an element at the end of the list
# insert : insert() adds and element at specified index
# extends : extend() adds multiple elements to the list.
# remove : remove() removes the specified value
# pop : pop() removes element based on index. If index is not given, pop() removes the last element
# clear : clear() removes all elements from the list.
# del : del can delete an element or entire list.

# Append
courses = ["Java","Python"]
courses.append("GenaI")
print(courses)

# Insert
courses.insert(1,"Java")
print(courses)

# Extend
frontend = ["HTML","CSS"]
backend = ["Python","Django"]
frontend.extend(backend)
print(frontend)

#Remove
courses.remove("Java")
print(courses)
courses.remove("Java")
print(courses)

# pop
courses.pop()
print(courses)

#clear
courses.clear()
print(courses)

#delete
courses = ["Python","Java","C++"]
del courses[1]
print(courses)

################## List functions ############

print(len(courses))

numbers = [1, 3, 6, 9, 2]
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)

# List with for loop
names = ["Deepika","Karuna","Radhi","Dhanam"]
for name in names:
    print(name)
    print(len(name))

#######
# normal way
numbers = []
for i in range(1,11):
    numbers.append(i)
print(numbers)

# List comprehension
numbers = [i for i in range(1,11)]
print(numbers)

# Square of numbers in normal way
squares = []
for i in range(1,6):
    squares.append(i*i)
print(squares)

# using list comprehension square of numbers
squares =[i**2 for i in range(1,6)]
print(squares)

# print event numbers
even_num = []
for i in range(1,11):
    if i % 2 == 0:
        even_num.append(i)
print(even_num)

# print event numbers using list comprehension
even_nums = [i for i in range (1,11) if i % 2 == 0]
print(even_nums)

# Upper case
names = ["Deepika","Karuna","Radhi","Dhanam"]
for name in names:
    print(name.upper())

# using list comprehension upper case
upper_case = [name.upper() for name in names]
print(upper_case)

# student grade
marks = [10,20,30,90,80,100]
results = ["Pass" if mark>=35 else "Fail" for mark in marks]
print(results)

# GST
prices = [1000,2000,5000,10000]
price_with_gst = [price * 0.18 for price in prices]
print(price_with_gst)