import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,30,40,50]

plt.plot(x,y)
plt.title("Simple Line Chart")
plt.xlabel("x values")
plt.ylabel("y values")

plt.show()

x = ["Deepika","Karuna","Radhi","Kanu"]
y = [75,80,90,100]
plt.bar(x,y)
plt.title("Student Marks")
plt.xlabel("Student Names")
plt.ylabel("y values")

plt.show()