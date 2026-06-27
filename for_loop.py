# range (Start,stop)
for i in range(1,11):
    print(i)

# range(stop)
for i in range(20):
    print(i)

# range (Start,stop,step)
for i in range(2,10,2):
    print(i)

# Take student name and print each name using list
students = ["Deepika","Karuna","Radhi"]
for name in students:
    print(name)

# using string
name = "Deepika"
for ch in name:
    print(ch)

# using tuple
courses = ("Python","Java","GenaI")
for course in courses:
    print(course)

# using set
places = {"Hyd","Pune","Chennai"}
for place in places:
    print(place)

# using dictionary
students ={
    "id": 101,
    "name": "Deepika",
    "gender": "Female",
}
for key in students:
    print(key,"-->",students[key])

# Cart prices for items
cart_prices = [1000,2000,3000,4000]
total = 0
for price in cart_prices:
    total = total +price
print("Total card Price ::", total)