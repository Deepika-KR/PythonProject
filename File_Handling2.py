with open("students.txt", "r") as file:
    data = file.read()
    print(data)

with open("courses.txt", "w") as file:
    file.write("JAVA\n")
    file.write("PYTHON\n")
    file.write("GEN AI\n")

## Check File Exists
import os
if os.path.exists("students.txt"):
    print("File exists")
else:
    print("File not found")

## Delete File
import os
if os.path.exists("students.txt"):
    os.remove("students.txt")
    print("File deleted")
else:
    print("File not found")

## Rename File
import os
os.rename("students.txt", "student_details.txt")
print("File renamed successfully")

## Create Folder
import os
os.mkdir("reports")
print("Folder created successfully")