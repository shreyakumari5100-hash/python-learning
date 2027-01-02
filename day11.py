#python modules: A file containing a set of functions you want to include in your application

#1> MATH modules
import math
print(math.pi)
print(math.e)
print(math.factorial(5))
print(math.ceil(6.3))
print(math.floor(6.9))
print(math.sqrt(100))


#2>Random modules
import random
print(random.randint(1,100))

a=[1,2,3,4,5]
print(random.shuffle(a))
print(a)


#3>Time module
import time
print(time.time())
print(time.ctime())
print("Hello")
time.sleep(1)
print("world")

#4>os module
import os
print(os.getcwd())
print(os.listdir())