student = {
    "name" : "Deepika",
    "age" : 33,
    "courses" : "Gen AI",
    "Marks"  : 90
}
print(student)
print(student["name"]) # if key not present it gives error
print(student.get("gener")) # if key not present it gives None
print(student.get("City","hyd")) # if key not present gives default values

# Adding new key-value pair
student["grade"] = "A"
print(student)

student["name"] = "Karuna"
print(student)

# Dictionary Operations
print(student.keys())
print(student.values())
print(student.items())

# update is used to update dictionary values or add new key-value pairs
student.update({"name": "Kanu"})
print(student)

# pop removes value based on key
student.pop("grade")
print(student)

# popItem() removes the last inserted key-value pair
student.popitem()
print(student)

# clear : removes all key-value pairs from dictionary
# del : Delete entire dictionary from memory

del student["name"]
print(student)

# working with nested Dictionary
students = {
    "s1":{
    "name" : "Deepika",
    "age" : 33,
    "courses" : "Gen AI",
    "Marks" : 90
},
    "s2": {
        "name" : "Karuna",
        "age" : 36,
        "courses" : "Python",
        "Marks" : 89
}
}
print(students)
print(students["s1"])
print(students["s2"])
print(students["s1"]["name"])
print(students["s2"]["name"])

student ={
    "name" : "Deepika",
    "age" : 33,
    "courses" : "Gen AI",
}

for key,value in student.items():
    print(key,"--",value)

places = {}
print(type(places))

print(students,type(students["s2"]))