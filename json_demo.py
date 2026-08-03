import json

student = {
    "id": "101",
    "name": "Deepika",
    "course" : "Gen AI",
    "Fee" : 25000
    }
student_json = json.dumps(student, sort_keys=True, indent=4)
print(type(student))
print(student_json)
print(type(student_json))
print("------------------------")

##########

student = json.loads(student_json)
print(student)
print(type(student))
print("------------------------")

with open("student.json", "w") as file:
    json.dump(student, file,indent=4)
print("Json File Created")
print("------------------------")

with open("student.json", "r") as file:
    student = json.load(file)
    print(student)