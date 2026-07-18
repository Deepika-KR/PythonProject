import keyword
import sys
import math
import random
import datetime
import os


print(keyword.kwlist)
a =20
print(type(a),sys.getsizeof(a))

print(math.sqrt(25))
print(math.pow(2,3))
print(math.factorial(5))
print(math.pi)
print(math.ceil(10.2))
print(math.floor(10.2))

print(random.randint(1,10))
print(random.randint(10000,90000))

today = datetime.date.today()
now = datetime.datetime.now()
print("Today date:",today)
print("Today date & time:",now)

print(os.getcwd())
print(sys.version)




