courses = ["Python\n","Java\n","GenAI\n"]
file =open("courses.txt","w")
file.writelines(courses)
file.close()

# Write method
file = open("courses.txt", "w")
file.write("Python\n")
file.write("Java\n")
file.write("DevOps\n")
file.close()